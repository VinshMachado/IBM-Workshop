"""
page4_market_trends.py
Task 5 – Page 4: Market Trends visualizations.
Columns used: year, state, city_tier, ex_showroom_price_inr_lakhs,
              driving_range_km, buyer_satisfaction_score, annual_co2_saved_tons
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

sns.set_theme(style="whitegrid")
PALETTE = "viridis"
OUTPUT_DIR = "output/page4_market_trends"


def _save(fig: plt.Figure, filename: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    return path


def plot_by_year(df: pd.DataFrame) -> str:
    """Line chart – total EV sales count per year."""
    yearly = df.groupby("year").size().reset_index(name="count")
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.lineplot(data=yearly, x="year", y="count", marker="o",
                 color="steelblue", linewidth=2.5, ax=ax)
    ax.fill_between(yearly["year"], yearly["count"], alpha=0.15, color="steelblue")
    ax.set_title("EV Sales Growth by Year", fontsize=14, fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sales Count")
    ax.set_xticks(yearly["year"].unique())
    for _, row in yearly.iterrows():
        ax.text(row["year"], row["count"] + 5, int(row["count"]),
                ha="center", va="bottom", fontsize=9)
    return _save(fig, "by_year.png")


def plot_by_state(df: pd.DataFrame) -> str:
    """Horizontal bar chart – EV count per state."""
    counts = df["state"].value_counts().reset_index()
    counts.columns = ["state", "count"]
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.barplot(data=counts, y="state", x="count", hue="state",
                palette=PALETTE, legend=False, ax=ax, orient="h")
    ax.set_title("EV Adoption by State", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Buyers")
    ax.set_ylabel("State")
    for bar in ax.patches:
        ax.text(bar.get_width() + 2, bar.get_y() + bar.get_height() / 2,
                int(bar.get_width()), ha="left", va="center", fontsize=8)
    return _save(fig, "by_state.png")


def plot_by_city_tier(df: pd.DataFrame) -> str:
    """Stacked bar – EV count by year and city tier."""
    pivot = (df.groupby(["year", "city_tier"])
               .size()
               .unstack(fill_value=0))
    fig, ax = plt.subplots(figsize=(10, 6))
    pivot.plot(kind="bar", stacked=True, ax=ax,
               colormap="Set2", width=0.6)
    ax.set_title("EV Sales by Year and City Tier", fontsize=14, fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sales Count")
    ax.legend(title="City Tier", bbox_to_anchor=(1.01, 1), loc="upper left")
    plt.xticks(rotation=0)
    plt.tight_layout()
    return _save(fig, "by_city_tier.png")


def plot_price_distribution(df: pd.DataFrame) -> str:
    """Histogram + KDE – ex-showroom price distribution by vehicle category."""
    cats = df["vehicle_category"].unique()
    n = len(cats)
    ncols = 3
    nrows = -(-n // ncols)   # ceiling division
    fig, axes = plt.subplots(nrows, ncols, figsize=(15, 4 * nrows))
    fig.suptitle("Ex-Showroom Price Distribution (INR Lakhs)",
                 fontsize=14, fontweight="bold")
    axes_flat = axes.flat if hasattr(axes, "flat") else [axes]
    for ax, cat in zip(axes_flat, sorted(cats)):
        sub = df[df["vehicle_category"] == cat]["ex_showroom_price_inr_lakhs"]
        sns.histplot(sub, bins=20, kde=True, ax=ax, color="coral")
        ax.set_title(cat, fontsize=10)
        ax.set_xlabel("Price (Lakhs)")
        ax.set_ylabel("Count")
    # hide any unused axes
    for ax in list(axes_flat)[len(cats):]:
        ax.set_visible(False)
    plt.tight_layout()
    return _save(fig, "price_distribution.png")


def plot_yearly_price_trend(df: pd.DataFrame) -> str:
    """Line chart – avg ex-showroom price per year by vehicle category."""
    trend = (df.groupby(["year", "vehicle_category"])["ex_showroom_price_inr_lakhs"]
             .mean()
             .reset_index())
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=trend, x="year", y="ex_showroom_price_inr_lakhs",
                 hue="vehicle_category", marker="o", linewidth=2, ax=ax)
    ax.set_title("Yearly Avg Ex-Showroom Price Trend (INR Lakhs)",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Avg Price (Lakhs)")
    ax.set_xticks(trend["year"].unique())
    ax.legend(title="Category", bbox_to_anchor=(1.01, 1), loc="upper left",
              fontsize=8)
    plt.tight_layout()
    return _save(fig, "yearly_price_trend.png")


def plot_price_by_state(df: pd.DataFrame) -> str:
    """Box plot – price spread across states."""
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=df, x="state", y="ex_showroom_price_inr_lakhs",
                hue="state", palette="Set3", legend=False, ax=ax)
    ax.set_title("Ex-Showroom Price Distribution Across States",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("State")
    ax.set_ylabel("Ex-Showroom Price (Lakhs)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    return _save(fig, "price_by_state.png")


def plot_satisfaction_by_year(df: pd.DataFrame) -> str:
    """Line chart – average buyer satisfaction score by year."""
    sat = df.groupby("year")["buyer_satisfaction_score"].mean().reset_index()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.lineplot(data=sat, x="year", y="buyer_satisfaction_score",
                 marker="o", color="green", linewidth=2.5, ax=ax)
    ax.set_title("Avg Buyer Satisfaction Score by Year",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Avg Satisfaction Score")
    ax.set_xticks(sat["year"].unique())
    ax.set_ylim(1, 5)
    for _, row in sat.iterrows():
        ax.text(row["year"], row["buyer_satisfaction_score"] + 0.03,
                f"{row['buyer_satisfaction_score']:.2f}",
                ha="center", va="bottom", fontsize=9)
    return _save(fig, "satisfaction_by_year.png")


def build_page(df: pd.DataFrame) -> list:
    """Generate all Page 4 charts and return saved file paths."""
    paths = [
        plot_by_year(df),
        plot_by_state(df),
        plot_by_city_tier(df),
        plot_price_distribution(df),
        plot_yearly_price_trend(df),
        plot_price_by_state(df),
        plot_satisfaction_by_year(df),
    ]
    print("Page 4 - Market Trends: saved", paths)
    return paths


if __name__ == "__main__":
    from data_preparation import prepare_data
    build_page(prepare_data())
