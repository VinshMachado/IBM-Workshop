
# EV Data Insights Dashboard - Plan

## Task 1: Data Preparation
- [x] Import required libraries
- [x] Load dataset using Pandas (`load_data`)
- [x] Create DataFrame using NumPy (`build_dataframe`)
- [x] Handle missing/null values — mode for categoricals, median for numerics (`handle_missing_values`)
- [x] Remove duplicate records (`remove_duplicates`)
- [x] Clean column names and text values (`clean_column_names`, `clean_text_values`)
- [x] Fix incorrect data types — int cols: year, month, etc.; float cols: price, battery, etc. (`fix_data_types`)

**Output:** `data_preparation.py` — `prepare_data()` full pipeline returning a clean 4 000-row DataFrame.

---

## Task 2: Page 1 - Audience
Create visualizations for:
- [x] Group by `city_tier` — bar chart (`plot_city_tier`)
- [x] Group by `buyer_age_group` — bar chart (`plot_age_group`)
- [x] Group by `annual_income_bracket` — horizontal bar chart (`plot_annual_income`)
- [x] Group by `primary_usage` — pie chart (`plot_primary_usage`)

**Output:** `page1_audience.py` — 4 PNG charts saved to `output/page1_audience/`.

---

## Task 3: Page 2 - Motivation to Buy
Create visualizations for:
- [x] Group by `home_charging_available` — pie chart (`plot_home_charging`)
- [x] Group by `primary_adoption_driver` — horizontal bar chart (`plot_adoption_driver`)
- [x] Group by `petrol_price_per_liter_inr` — histogram + KDE (`plot_petrol_price`)
- [x] Group by `fast_charge_time_hours` — histogram + KDE (`plot_fast_charging_time`)
- [x] Group by `battery_capacity_kwh` by vehicle category — box plot (`plot_battery_capacity`)

**Output:** `page2_motivation.py` — 5 PNG charts saved to `output/page2_motivation/`.

---

## Task 4: Page 3 - Vehicle Analysis
Create visualizations for:
- [x] Group by `manufacturer` — horizontal bar chart (`plot_manufacturer`)
- [x] Group by `model_name` — top 15 horizontal bar chart (`plot_model_name`)
- [x] Group by `vehicle_category` — side-by-side count + avg price chart (`plot_vehicle_category`)

**Output:** `page3_vehicle.py` — 3 PNG charts saved to `output/page3_vehicle/`.

---

## Task 5: Page 4 - Market Trends
Create visualizations for:
- [x] Analyze by `year` — line chart with area fill (`plot_by_year`)
- [x] Analyze by `state` — horizontal bar chart (`plot_by_state`)
- [x] Analyze by `city_tier` per year — stacked bar chart (`plot_by_city_tier`)
- [x] Analyze `ex_showroom_price` distribution per vehicle category — subplots histogram + KDE (`plot_price_distribution`)
- [x] Identify yearly price trends per vehicle category — line chart (`plot_yearly_price_trend`)
- [x] Compare prices across states — box plot (`plot_price_by_state`)
- [x] Track `buyer_satisfaction_score` by year — line chart (`plot_satisfaction_by_year`)

**Output:** `page4_market_trends.py` — 7 PNG charts saved to `output/page4_market_trends/`.

---

## Task 6: Final Output
- [x] Organise all visualisations across 4 page modules
- [x] Add chart titles and axis labels to every plot
- [x] Export cleaned dataset as CSV → `output/ev_data_clean.csv`
- [x] Assemble 2×2 summary dashboard image → `output/dashboard_summary.png`

**Output:** `dashboard.py` — `run()` orchestrates all pages and exports summary.

---

## Task 7: FastAPI Web Server
Convert the dashboard into a live website using FastAPI + uvicorn.

- [x] Create `main.py` — FastAPI application entry point
- [x] On startup: run full data preparation + all chart generation pipeline automatically
- [x] `GET /` — serve `web/index.html` SPA
- [x] `GET /static/*` — serve `web/styles.css`, `web/app.js` (mounted at `/static`)
- [x] `GET /charts/{page}/{filename}` — serve generated PNG charts from `output/`
- [x] `GET /api/data` — return `{ records, states }` JSON (4 000 slim records for state filter)
- [x] `GET /api/metrics?state=All` — server-side KPI computation (count, avg price, avg satisfaction, total CO₂, top state, avg range, battery capacity, fast-charge time, and subsidy)
- [x] `GET /download/csv` — stream `output/ev_data_clean.csv` as a file download
- [x] `POST /api/refresh` — background task to re-run the full pipeline
- [x] Update `web/app.js` — replace local `../output/` file paths with FastAPI routes (`/charts/`, `/api/data`, `/api/metrics`, `/download/csv`)
- [x] Update `web/index.html` — fix asset paths to `/static/styles.css` and `/static/app.js`
- [x] Add `fastapi`, `uvicorn[standard]`, `python-multipart` to `requirements.txt`

**Run:**
```bash
.\venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000
```
Then open **http://localhost:8000**.

