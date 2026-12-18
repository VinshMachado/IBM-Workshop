"""
main.py
FastAPI server for the EV Data Insights Dashboard.

Endpoints
---------
GET  /                         → serves the dashboard SPA (index.html)
GET  /api/data                 → JSON: { records, states }
GET  /api/metrics?state=All    → JSON: computed KPI cards
GET  /charts/{page}/{filename} → serves generated PNG charts
GET  /download/csv             → streams the cleaned CSV
POST /api/refresh              → re-runs the full data + chart pipeline

Usage
-----
  uvicorn main:app --reload
"""
import os
import io
import json
import threading

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # must be before any other matplotlib imports

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import (
    FileResponse,
    JSONResponse,
    StreamingResponse,
    HTMLResponse,
)
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from data_preparation import prepare_data
from page1_audience import build_page as build_page1
from page2_motivation import build_page as build_page2
from page3_vehicle import build_page as build_page3
from page4_market_trends import build_page as build_page4

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "ev_adoption_analysis_dataset_4000.csv")
CLEAN_CSV = os.path.join(BASE_DIR, "output", "ev_data_clean.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
WEB_DIR = os.path.join(BASE_DIR, "web")

# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
app = FastAPI(title="EV Pulse Dashboard", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# In-memory state
# ---------------------------------------------------------------------------
_df: pd.DataFrame | None = None
_lock = threading.Lock()


def _run_pipeline() -> pd.DataFrame:
    """Run the full data preparation + chart generation pipeline."""
    df = prepare_data(CSV_PATH)

    # Export cleaned CSV
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(CLEAN_CSV, index=False)
    print(f"Cleaned CSV exported -> {CLEAN_CSV}")

    # Generate all charts
    build_page1(df)
    build_page2(df)
    build_page3(df)
    build_page4(df)
    print("All charts generated.")
    return df


def _get_df() -> pd.DataFrame:
    """Return the cached DataFrame, running the pipeline on first call."""
    global _df
    if _df is None:
        with _lock:
            if _df is None:  # double-checked locking
                _df = _run_pipeline()
    return _df


# ---------------------------------------------------------------------------
# Startup
# ---------------------------------------------------------------------------
@app.on_event("startup")
def on_startup():
    _get_df()


# ---------------------------------------------------------------------------
# Static files
# /charts/<page>/<file>  — generated PNG charts
# /static/styles.css, /static/app.js  — web assets
# ---------------------------------------------------------------------------
app.mount("/charts", StaticFiles(directory=OUTPUT_DIR), name="charts")
app.mount("/static", StaticFiles(directory=WEB_DIR), name="static")

# ---------------------------------------------------------------------------
# SPA root
# ---------------------------------------------------------------------------
@app.get("/", response_class=HTMLResponse)
def index():
    with open(os.path.join(WEB_DIR, "index.html"), encoding="utf-8") as f:
        return HTMLResponse(content=f.read())


# ---------------------------------------------------------------------------
# Statistical Concepts page
# ---------------------------------------------------------------------------
@app.get("/statistical-concepts", response_class=HTMLResponse)
def statistical_concepts():
    with open(os.path.join(WEB_DIR, "statistical-concepts.html"), encoding="utf-8") as f:
        return HTMLResponse(content=f.read())


# ---------------------------------------------------------------------------
# API – data payload (records + state list for the filter dropdown)
# ---------------------------------------------------------------------------
@app.get("/api/data")
def get_data():
    df = _get_df()
    # Slim down to only the columns the frontend needs
    subset = df[
        [
            "state",
            "ex_showroom_price_inr_lakhs",
            "buyer_satisfaction_score",
            "annual_co2_saved_tons",
            "driving_range_km",
            "battery_capacity_kwh",
            "fast_charge_time_hours",
            "govt_subsidy_inr",
        ]
    ].rename(
        columns={
            "ex_showroom_price_inr_lakhs": "price",
            "buyer_satisfaction_score": "satisfaction",
            "annual_co2_saved_tons": "co2",
            "battery_capacity_kwh": "battery_capacity",
            "fast_charge_time_hours": "fast_charge_time",
            "govt_subsidy_inr": "govt_subsidy",
        }
    )
    records = subset.to_dict(orient="records")
    states = sorted(df["state"].dropna().unique().tolist())
    return JSONResponse({"records": records, "states": states})


# ---------------------------------------------------------------------------
# API – KPI metrics (optionally filtered by state)
# ---------------------------------------------------------------------------
@app.get("/api/metrics")
def get_metrics(state: str = "All"):
    df = _get_df()
    filtered = df if state == "All" else df[df["state"] == state]

    if filtered.empty:
        raise HTTPException(status_code=404, detail=f"No data for state: {state}")

    avg_price = float(filtered["ex_showroom_price_inr_lakhs"].mean())
    avg_satisfaction = float(filtered["buyer_satisfaction_score"].mean())
    total_co2 = float(filtered["annual_co2_saved_tons"].sum())
    avg_driving_range = float(filtered["driving_range_km"].mean())
    avg_battery_capacity = float(filtered["battery_capacity_kwh"].mean())
    avg_fast_charge_time = float(filtered["fast_charge_time_hours"].mean())
    avg_govt_subsidy = float(filtered["govt_subsidy_inr"].mean())

    top_state_series = filtered["state"].value_counts()
    top_state = top_state_series.index[0] if not top_state_series.empty else "N/A"

    return {
        "records": int(len(filtered)),
        "avg_price": round(avg_price, 2),
        "avg_satisfaction": round(avg_satisfaction, 2),
        "total_co2": round(total_co2, 1),
        "top_state": top_state,
        "avg_driving_range_km": round(avg_driving_range, 1),
        "avg_battery_capacity_kwh": round(avg_battery_capacity, 1),
        "avg_fast_charge_time_hours": round(avg_fast_charge_time, 1),
        "avg_govt_subsidy_inr": round(avg_govt_subsidy),
    }


# ---------------------------------------------------------------------------
# API – download cleaned CSV
# ---------------------------------------------------------------------------
@app.get("/download/csv")
def download_csv():
    if not os.path.exists(CLEAN_CSV):
        raise HTTPException(status_code=404, detail="Cleaned CSV not yet generated.")
    return FileResponse(
        path=CLEAN_CSV,
        media_type="text/csv",
        filename="ev_data_clean.csv",
    )


# ---------------------------------------------------------------------------
# API – refresh (re-run pipeline)
# ---------------------------------------------------------------------------
@app.post("/api/refresh")
def refresh_pipeline(background_tasks: BackgroundTasks):
    global _df

    def _refresh():
        global _df
        with _lock:
            _df = _run_pipeline()

    background_tasks.add_task(_refresh)
    return {"status": "refresh started"}
