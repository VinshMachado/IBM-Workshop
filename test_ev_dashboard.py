"""
test_ev_dashboard.py
Unit tests covering Tasks 1-6 of the EV Data Insights Dashboard.
Uses: ev_adoption_analysis_dataset_4000.csv
"""
import json
import os
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))

REAL_CSV = "ev_adoption_analysis_dataset_4000.csv"
CLEAN_CSV = "output/ev_data_clean.csv"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _small_df() -> pd.DataFrame:
    """Return a minimal synthetic DataFrame matching the real dataset schema."""
    np.random.seed(0)
    n = 60
    manufacturers = ["Tata Motors", "MG Motor", "Ola Electric", "Ather Energy"]
    vehicle_cats  = ["2-Wheeler", "4-Wheeler SUV", "4-Wheeler Sedan",
                     "4-Wheeler Hatchback", "3-Wheeler", "Commercial Fleet"]
    man = np.random.choice(manufacturers, n)
    return pd.DataFrame({
        "record_id":                    [f"EV-{i}" for i in range(n)],
        "year":                         np.random.choice([2020, 2021, 2022, 2023, 2024], n),
        "month":                        np.random.choice(range(1, 13), n),
        "state":                        np.random.choice(["Maharashtra", "Karnataka", "Delhi"], n),
        "city_tier":                    np.random.choice(["Tier 1", "Tier 2", "Tier 3"], n),
        "vehicle_category":             np.random.choice(vehicle_cats, n),
        "manufacturer":                 man,
        "model_name":                   np.random.choice(["Nexon EV", "ZS EV", "S1 Pro"], n),
        "battery_capacity_kwh":         np.random.uniform(2.0, 80.0, n),
        "driving_range_km":             np.random.randint(80, 500, n),
        "ex_showroom_price_inr_lakhs":  np.random.uniform(1.0, 45.0, n),
        "govt_subsidy_inr":             np.random.randint(5000, 200000, n),
        "fast_charge_time_hours":       np.random.uniform(0.5, 8.0, n),
        "public_chargers_in_district":  np.random.randint(5, 200, n),
        "petrol_price_per_liter_inr":   np.random.uniform(70.0, 115.0, n),
        "buyer_age_group":              np.random.choice(["18-25", "26-35", "36-45", "46-60", "60+"], n),
        "annual_income_bracket":        np.random.choice(["<5 LPA", "5-10 LPA", "10-20 LPA",
                                                          "20-35 LPA", ">35 LPA"], n),
        "primary_usage":                np.random.choice(["Daily Commute", "Family/City",
                                                          "Long Distance", "Commercial/Delivery"], n),
        "home_charging_available":      np.random.choice(["Yes", "No"], n),
        "annual_co2_saved_tons":        np.random.uniform(0.3, 3.5, n),
        "buyer_satisfaction_score":     np.random.uniform(1.0, 5.0, n),
        "primary_adoption_driver":      np.random.choice(["Fuel Cost Savings", "Environmental Concern",
                                                          "Govt Subsidies", "Low Maintenance",
                                                          "Tech & Features"], n),
    })


# ---------------------------------------------------------------------------
# Task 1 – Data Preparation
# ---------------------------------------------------------------------------

class TestDataPreparation:

    def test_real_csv_exists(self):
        assert os.path.exists(REAL_CSV), f"Real CSV not found at {REAL_CSV}"

    def test_load_data_returns_dataframe(self):
        from data_preparation import load_data
        df = load_data(REAL_CSV)
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 4000

    def test_build_dataframe_numeric_columns(self):
        from data_preparation import build_dataframe
        df = _small_df()
        df2 = build_dataframe(df.copy())
        for col in ["battery_capacity_kwh", "ex_showroom_price_inr_lakhs",
                    "fast_charge_time_hours"]:
            assert df2[col].dtype in (np.float64, np.float32)

    def test_handle_missing_values_no_nulls(self):
        from data_preparation import handle_missing_values
        df = _small_df()
        # inject nulls
        df.loc[0, "annual_income_bracket"] = None
        df.loc[1, "fast_charge_time_hours"] = np.nan
        df2 = handle_missing_values(df.copy())
        assert df2.isnull().sum().sum() == 0

    def test_remove_duplicates(self):
        from data_preparation import remove_duplicates
        df = _small_df()
        df_dup = pd.concat([df, df.iloc[:5]], ignore_index=True)
        df_clean = remove_duplicates(df_dup)
        assert len(df_clean) == len(df)

    def test_clean_column_names(self):
        from data_preparation import clean_column_names
        df = pd.DataFrame({"Col A": [1], "Col B": [2]})
        df2 = clean_column_names(df)
        assert list(df2.columns) == ["col_a", "col_b"]

    def test_clean_text_values(self):
        from data_preparation import clean_text_values
        df = pd.DataFrame({"name": ["  Alice ", " Bob"], "value": [1, 2]})
        df2 = clean_text_values(df)
        assert df2["name"].tolist() == ["Alice", "Bob"]

    def test_fix_data_types(self):
        from data_preparation import fix_data_types
        df = _small_df()
        df["year"] = df["year"].astype(str)
        df2 = fix_data_types(df.copy())
        assert df2["year"].dtype in (np.int64, np.int32)

    def test_prepare_data_pipeline(self):
        from data_preparation import prepare_data
        df = prepare_data(REAL_CSV)
        assert isinstance(df, pd.DataFrame)
        assert df.isnull().sum().sum() == 0
        expected_cols = {"year", "city_tier", "buyer_age_group",
                         "annual_income_bracket", "primary_usage",
                         "manufacturer", "ex_showroom_price_inr_lakhs",
                         "home_charging_available", "primary_adoption_driver"}
        assert expected_cols.issubset(set(df.columns))


# ---------------------------------------------------------------------------
# Task 2 – Page 1: Audience
# ---------------------------------------------------------------------------

class TestPage1Audience:

    def setup_method(self):
        from data_preparation import prepare_data
        self.df = prepare_data(REAL_CSV)

    def test_plot_city_tier_returns_path(self):
        from page1_audience import plot_city_tier
        path = plot_city_tier(self.df)
        assert os.path.exists(path)
        assert path.endswith(".png")

    def test_plot_age_group_returns_path(self):
        from page1_audience import plot_age_group
        path = plot_age_group(self.df)
        assert os.path.exists(path)

    def test_plot_annual_income_returns_path(self):
        from page1_audience import plot_annual_income
        path = plot_annual_income(self.df)
        assert os.path.exists(path)

    def test_plot_primary_usage_returns_path(self):
        from page1_audience import plot_primary_usage
        path = plot_primary_usage(self.df)
        assert os.path.exists(path)

    def test_build_page_returns_four_paths(self):
        from page1_audience import build_page
        paths = build_page(self.df)
        assert len(paths) == 4
        for p in paths:
            assert os.path.exists(p)


# ---------------------------------------------------------------------------
# Task 3 – Page 2: Motivation to Buy
# ---------------------------------------------------------------------------

class TestPage2Motivation:

    def setup_method(self):
        from data_preparation import prepare_data
        self.df = prepare_data(REAL_CSV)

    def test_plot_home_charging(self):
        from page2_motivation import plot_home_charging
        path = plot_home_charging(self.df)
        assert os.path.exists(path)

    def test_plot_adoption_driver(self):
        from page2_motivation import plot_adoption_driver
        path = plot_adoption_driver(self.df)
        assert os.path.exists(path)

    def test_plot_petrol_price(self):
        from page2_motivation import plot_petrol_price
        path = plot_petrol_price(self.df)
        assert os.path.exists(path)

    def test_plot_fast_charging_time(self):
        from page2_motivation import plot_fast_charging_time
        path = plot_fast_charging_time(self.df)
        assert os.path.exists(path)

    def test_plot_battery_capacity(self):
        from page2_motivation import plot_battery_capacity
        path = plot_battery_capacity(self.df)
        assert os.path.exists(path)

    def test_build_page_returns_five_paths(self):
        from page2_motivation import build_page
        paths = build_page(self.df)
        assert len(paths) == 5
        for p in paths:
            assert os.path.exists(p)


# ---------------------------------------------------------------------------
# Task 4 – Page 3: Vehicle Analysis
# ---------------------------------------------------------------------------

class TestPage3Vehicle:

    def setup_method(self):
        from data_preparation import prepare_data
        self.df = prepare_data(REAL_CSV)

    def test_plot_manufacturer(self):
        from page3_vehicle import plot_manufacturer
        path = plot_manufacturer(self.df)
        assert os.path.exists(path)

    def test_plot_model_name(self):
        from page3_vehicle import plot_model_name
        path = plot_model_name(self.df)
        assert os.path.exists(path)

    def test_plot_vehicle_category(self):
        from page3_vehicle import plot_vehicle_category
        path = plot_vehicle_category(self.df)
        assert os.path.exists(path)

    def test_build_page_returns_three_paths(self):
        from page3_vehicle import build_page
        paths = build_page(self.df)
        assert len(paths) == 3
        for p in paths:
            assert os.path.exists(p)


# ---------------------------------------------------------------------------
# Task 5 – Page 4: Market Trends
# ---------------------------------------------------------------------------

class TestPage4MarketTrends:

    def setup_method(self):
        from data_preparation import prepare_data
        self.df = prepare_data(REAL_CSV)

    def test_plot_by_year(self):
        from page4_market_trends import plot_by_year
        path = plot_by_year(self.df)
        assert os.path.exists(path)

    def test_plot_by_state(self):
        from page4_market_trends import plot_by_state
        path = plot_by_state(self.df)
        assert os.path.exists(path)

    def test_plot_by_city_tier(self):
        from page4_market_trends import plot_by_city_tier
        path = plot_by_city_tier(self.df)
        assert os.path.exists(path)

    def test_plot_price_distribution(self):
        from page4_market_trends import plot_price_distribution
        path = plot_price_distribution(self.df)
        assert os.path.exists(path)

    def test_plot_yearly_price_trend(self):
        from page4_market_trends import plot_yearly_price_trend
        path = plot_yearly_price_trend(self.df)
        assert os.path.exists(path)

    def test_plot_price_by_state(self):
        from page4_market_trends import plot_price_by_state
        path = plot_price_by_state(self.df)
        assert os.path.exists(path)

    def test_plot_satisfaction_by_year(self):
        from page4_market_trends import plot_satisfaction_by_year
        path = plot_satisfaction_by_year(self.df)
        assert os.path.exists(path)

    def test_build_page_returns_seven_paths(self):
        from page4_market_trends import build_page
        paths = build_page(self.df)
        assert len(paths) == 7
        for p in paths:
            assert os.path.exists(p)


# ---------------------------------------------------------------------------
# Task 6 – Final Output
# ---------------------------------------------------------------------------

class TestFinalOutput:

    def test_clean_csv_exported(self):
        """CSV export created after running the dashboard."""
        from dashboard import export_clean_csv
        from data_preparation import prepare_data
        df = prepare_data(REAL_CSV)
        path = export_clean_csv(df)
        assert os.path.exists(path)
        reloaded = pd.read_csv(path)
        assert len(reloaded) == 4000
        assert reloaded.isnull().sum().sum() == 0

    def test_full_dashboard_run(self):
        """End-to-end run produces the summary dashboard image."""
        from dashboard import run
        run()
        assert os.path.exists("output/dashboard_summary.png")
        assert os.path.exists(CLEAN_CSV)


class TestApiMetrics:

    def test_metrics_include_new_stats_and_respect_state_filter(self, monkeypatch):
        import main

        df = _small_df()
        monkeypatch.setattr(main, "_get_df", lambda: df)

        payload = json.loads(main.get_data().body)
        assert {
            "driving_range_km",
            "battery_capacity",
            "fast_charge_time",
            "govt_subsidy",
        }.issubset(payload["records"][0])

        state = df["state"].iloc[0]
        filtered = df[df["state"] == state]
        metrics = main.get_metrics(state)

        assert metrics["records"] == len(filtered)
        assert np.isclose(
            metrics["avg_driving_range_km"],
            round(filtered["driving_range_km"].mean(), 1),
        )
        assert np.isclose(
            metrics["avg_battery_capacity_kwh"],
            round(filtered["battery_capacity_kwh"].mean(), 1),
        )
        assert np.isclose(
            metrics["avg_fast_charge_time_hours"],
            round(filtered["fast_charge_time_hours"].mean(), 1),
        )
        assert np.isclose(
            metrics["avg_govt_subsidy_inr"],
            round(filtered["govt_subsidy_inr"].mean()),
        )
