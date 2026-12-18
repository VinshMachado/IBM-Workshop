"""
data_preparation.py
Task 1 – Load, clean, and prepare the EV dataset.
Works with ev_adoption_analysis_dataset_4000.csv (22 columns, 4 000 rows).
Returns a clean DataFrame ready for visualisation.
"""
import numpy as np
import pandas as pd

DEFAULT_PATH = "ev_adoption_analysis_dataset_4000.csv"


def load_data(path: str = DEFAULT_PATH) -> pd.DataFrame:
    """Load dataset from CSV using Pandas."""
    df = pd.read_csv(path)
    return df


def build_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Re-create numeric columns from their NumPy arrays (NumPy DataFrame step)."""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    for col in numeric_cols:
        df[col] = np.array(df[col].values)
    return df


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing/null values: mode for categoricals, median for numerics."""
    cat_cols = df.select_dtypes(include=["object"]).columns
    for col in cat_cols:
        mode_val = df[col].mode()
        if not mode_val.empty:
            df[col] = df[col].fillna(mode_val[0])

    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate records."""
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    print(f"Removed {before - after} duplicate rows ({before} -> {after})")
    return df.reset_index(drop=True)


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Standardise column names: lowercase, strip whitespace, spaces -> underscores."""
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df


def clean_text_values(df: pd.DataFrame) -> pd.DataFrame:
    """Strip leading/trailing whitespace from all string columns."""
    str_cols = df.select_dtypes(include=["object"]).columns
    for col in str_cols:
        df[col] = df[col].str.strip()
    return df


def fix_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Cast columns to their correct types."""
    int_cols = ["year", "month", "driving_range_km",
                "govt_subsidy_inr", "public_chargers_in_district"]
    for col in int_cols:
        if col in df.columns:
            df[col] = df[col].astype(int)

    float_cols = ["battery_capacity_kwh", "ex_showroom_price_inr_lakhs",
                  "fast_charge_time_hours", "petrol_price_per_liter_inr",
                  "annual_co2_saved_tons", "buyer_satisfaction_score"]
    for col in float_cols:
        if col in df.columns:
            df[col] = df[col].astype(float)

    return df


def prepare_data(path: str = DEFAULT_PATH) -> pd.DataFrame:
    """
    Full pipeline:
      load -> numpy arrays -> handle missing -> remove duplicates
      -> clean column names -> clean text -> fix dtypes
    Returns clean DataFrame.
    """
    df = load_data(path)
    df = build_dataframe(df)
    df = handle_missing_values(df)
    df = remove_duplicates(df)
    df = clean_column_names(df)
    df = clean_text_values(df)
    df = fix_data_types(df)
    print(f"Clean dataset shape: {df.shape}")
    return df


if __name__ == "__main__":
    df = prepare_data()
    print(df.dtypes)
    print(df.isnull().sum())
