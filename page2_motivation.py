"""
page2_motivation.py
Task 3 – Page 2: Motivation to Buy visualizations.
Columns used: home_charging_available, primary_adoption_driver,
              petrol_price_per_liter_inr, fast_charge_time_hours,
              battery_capacity_kwh, govt_subsidy_inr
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

sns.set_theme(style="whitegrid")
PALETTE = "muted"
OUTPUT_DIR = "output/page2_motivation"


def _save(fig: plt.Figure, filename: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    return path


def plot_home_charging(df: pd.DataFrame) -> str:
    """Pie chart – home charging availability split."""
    counts = df["home_charging_available"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
           startangle=90,
           colors=sns.color_palette(PALETTE, len(counts)))
    ax.set_title("Home Charging Availability", fontsize=14, fontweight="bold")
    return _save(fig, "home_charging.png")


def plot_adoption_driver(df: pd.DataFrame) -> str:
    """Horizontal bar chart – primary adoption driver."""
    counts = df["primary_adoption_driver"].value_counts().reset_index()
    counts.columns = ["driver", "count"]
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=counts, y="driver", x="count", hue="driver",
                palette=PALETTE, legend=False, ax=ax, orient="h")
    ax.set_title("Primary Adoption Driver", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Buyers")
    ax.set_ylabel("Adoption Driver")
    for bar in ax.patches:
        ax.text(bar.get_width() + 3, bar.get_y() + bar.get_height() / 2,
                int(bar.get_width()), ha="left", va="center", fontsize=9)
    return _save(fig, "adoption_driver.png")


def plot_petrol_price(df: pd.DataFrame) -> str:
    """Histogram – distribution of petrol prices (continuous in real dataset)."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["petrol_price_per_liter_inr"], bins=20, kde=True,
                 color="steelblue", ax=ax)
    ax.set_title("Petrol Price Distribution (INR/L)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Petrol Price (INR/L)")
    ax.set_ylabel("Count")
    return _save(fig, "petrol_price.png")


def plot_fast_charging_time(df: pd.DataFrame) -> str:
    """Histogram + KDE – distribution of fast charging time."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["fast_charge_time_hours"], bins=20, kde=True,
                 color="darkorange", ax=ax)
    ax.set_title("Fast Charge Time Distribution (hours)",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Fast Charge Time (hours)")
    ax.set_ylabel("Count")
    return _save(fig, "fast_charging_time.png")


def plot_battery_capacity(df: pd.DataFrame) -> str:
    """Box plot – battery capacity by vehicle category."""
    fig, ax = plt.subplots(figsize=(10, 5))
    order = sorted(df["vehicle_category"].unique())
    sns.boxplot(data=df, x="vehicle_category", y="battery_capacity_kwh",
                hue="vehicle_category", order=order,
                palette=PALETTE, legend=False, ax=ax)
    ax.set_title("Battery Capacity by Vehicle Category (kWh)",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Vehicle Category")
    ax.set_ylabel("Battery Capacity (kWh)")
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    return _save(fig, "battery_capacity.png")


def build_page(df: pd.DataFrame) -> list:
    """Generate all Page 2 charts and return saved file paths."""
    paths = [
        plot_home_charging(df),
        plot_adoption_driver(df),
        plot_petrol_price(df),
        plot_fast_charging_time(df),
        plot_battery_capacity(df),
    ]
    print("Page 2 - Motivation to Buy: saved", paths)
    return paths


if __name__ == "__main__":
    from data_preparation import prepare_data
    build_page(prepare_data())
