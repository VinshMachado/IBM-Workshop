"""
page3_vehicle.py
Task 4 – Page 3: Vehicle Analysis visualizations.
Columns used: manufacturer, model_name, vehicle_category,
              ex_showroom_price_inr_lakhs, driving_range_km
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

sns.set_theme(style="whitegrid")
PALETTE = "tab10"
OUTPUT_DIR = "output/page3_vehicle"


def _save(fig: plt.Figure, filename: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    return path


def plot_manufacturer(df: pd.DataFrame) -> str:
    """Horizontal bar chart – EV count per manufacturer."""
    counts = df["manufacturer"].value_counts().reset_index()
    counts.columns = ["manufacturer", "count"]
    colors = sns.color_palette(PALETTE, len(counts))
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.barplot(data=counts, y="manufacturer", x="count", hue="manufacturer",
                palette=colors, legend=False, ax=ax, orient="h")
    ax.set_title("EV Sales by Manufacturer", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Vehicles")
    ax.set_ylabel("Manufacturer")
    for bar in ax.patches:
        ax.text(bar.get_width() + 3, bar.get_y() + bar.get_height() / 2,
                int(bar.get_width()), ha="left", va="center", fontsize=9)
    return _save(fig, "manufacturer.png")


def plot_model_name(df: pd.DataFrame) -> str:
    """Horizontal bar chart – top 15 models by count."""
    counts = df["model_name"].value_counts().head(15).reset_index()
    counts.columns = ["model_name", "count"]
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.barplot(data=counts, y="model_name", x="count", hue="model_name",
                palette=PALETTE, legend=False, ax=ax, orient="h")
    ax.set_title("Top 15 EV Models by Sales Count", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Vehicles")
    ax.set_ylabel("Model")
    for bar in ax.patches:
        ax.text(bar.get_width() + 2, bar.get_y() + bar.get_height() / 2,
                int(bar.get_width()), ha="left", va="center", fontsize=8)
    return _save(fig, "model_name.png")


def plot_vehicle_category(df: pd.DataFrame) -> str:
    """Side-by-side: count and avg ex-showroom price by vehicle category."""
    counts = df["vehicle_category"].value_counts().reset_index()
    counts.columns = ["vehicle_category", "count"]
    avg_price = (df.groupby("vehicle_category")["ex_showroom_price_inr_lakhs"]
                 .mean()
                 .reset_index()
                 .rename(columns={"ex_showroom_price_inr_lakhs": "avg_price"}))
    merged = counts.merge(avg_price, on="vehicle_category")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Vehicle Category Analysis", fontsize=14, fontweight="bold")

    # Count
    sns.barplot(data=merged, x="vehicle_category", y="count", hue="vehicle_category",
                palette=PALETTE, legend=False, ax=axes[0])
    axes[0].set_title("Sales Count by Vehicle Category")
    axes[0].set_xlabel("Vehicle Category")
    axes[0].set_ylabel("Count")
    plt.setp(axes[0].get_xticklabels(), rotation=15, ha="right")
    for bar in axes[0].patches:
        axes[0].text(bar.get_x() + bar.get_width() / 2,
                     bar.get_height() + 1,
                     int(bar.get_height()), ha="center", va="bottom", fontsize=8)

    # Avg price
    sns.barplot(data=merged, x="vehicle_category", y="avg_price", hue="vehicle_category",
                palette=PALETTE, legend=False, ax=axes[1])
    axes[1].set_title("Avg Ex-Showroom Price by Category (Lakhs)")
    axes[1].set_xlabel("Vehicle Category")
    axes[1].set_ylabel("Avg Price (INR Lakhs)")
    plt.setp(axes[1].get_xticklabels(), rotation=15, ha="right")
    for bar in axes[1].patches:
        axes[1].text(bar.get_x() + bar.get_width() / 2,
                     bar.get_height() + 0.1,
                     f"{bar.get_height():.1f}L",
                     ha="center", va="bottom", fontsize=8)

    plt.tight_layout()
    return _save(fig, "vehicle_category.png")


def build_page(df: pd.DataFrame) -> list:
    """Generate all Page 3 charts and return saved file paths."""
    paths = [
        plot_manufacturer(df),
        plot_model_name(df),
        plot_vehicle_category(df),
    ]
    print("Page 3 - Vehicle Analysis: saved", paths)
    return paths


if __name__ == "__main__":
    from data_preparation import prepare_data
    build_page(prepare_data())
