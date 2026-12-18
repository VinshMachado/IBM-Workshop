"""
page1_audience.py
Task 2 – Page 1: Audience visualizations.
Columns used: city_tier, buyer_age_group, annual_income_bracket, primary_usage
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

sns.set_theme(style="whitegrid")
PALETTE = "Set2"
OUTPUT_DIR = "output/page1_audience"


def _save(fig: plt.Figure, filename: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    return path


def plot_city_tier(df: pd.DataFrame) -> str:
    """Bar chart – EV adoption count by city tier."""
    counts = df["city_tier"].value_counts().reset_index()
    counts.columns = ["city_tier", "count"]
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.barplot(data=counts, x="city_tier", y="count", hue="city_tier",
                palette=PALETTE, legend=False, ax=ax)
    ax.set_title("EV Adoption by City Tier", fontsize=14, fontweight="bold")
    ax.set_xlabel("City Tier")
    ax.set_ylabel("Number of Buyers")
    for bar in ax.patches:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
                int(bar.get_height()), ha="center", va="bottom", fontsize=10)
    return _save(fig, "city_tier.png")


def plot_age_group(df: pd.DataFrame) -> str:
    """Bar chart – EV buyers by age group."""
    order = ["18-25", "26-35", "36-45", "46-60", "60+"]
    counts = (df["buyer_age_group"]
              .value_counts()
              .reindex(order, fill_value=0)
              .reset_index())
    counts.columns = ["buyer_age_group", "count"]
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=counts, x="buyer_age_group", y="count", hue="buyer_age_group",
                order=order, palette=PALETTE, legend=False, ax=ax)
    ax.set_title("EV Buyers by Age Group", fontsize=14, fontweight="bold")
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Number of Buyers")
    for bar in ax.patches:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 3,
                int(bar.get_height()), ha="center", va="bottom", fontsize=9)
    return _save(fig, "age_group.png")


def plot_annual_income(df: pd.DataFrame) -> str:
    """Horizontal bar chart – distribution by annual income bracket."""
    order = ["<5 LPA", "5-10 LPA", "10-20 LPA", "20-35 LPA", ">35 LPA"]
    counts = (df["annual_income_bracket"]
              .value_counts()
              .reindex(order, fill_value=0)
              .reset_index())
    counts.columns = ["annual_income_bracket", "count"]
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=counts, y="annual_income_bracket", x="count",
                hue="annual_income_bracket", order=order,
                palette=PALETTE, legend=False, ax=ax, orient="h")
    ax.set_title("EV Buyers by Annual Income Bracket", fontsize=14, fontweight="bold")
    ax.set_ylabel("Annual Income")
    ax.set_xlabel("Number of Buyers")
    for bar in ax.patches:
        ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height() / 2,
                int(bar.get_width()), ha="left", va="center", fontsize=9)
    return _save(fig, "annual_income.png")


def plot_primary_usage(df: pd.DataFrame) -> str:
    """Pie chart – distribution by primary usage."""
    counts = df["primary_usage"].value_counts()
    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax.pie(
        counts.values, labels=counts.index, autopct="%1.1f%%",
        startangle=140, colors=sns.color_palette(PALETTE, len(counts))
    )
    for at in autotexts:
        at.set_fontsize(9)
    ax.set_title("EV Buyers by Primary Usage", fontsize=14, fontweight="bold")
    return _save(fig, "primary_usage.png")


def build_page(df: pd.DataFrame) -> list:
    """Generate all Page 1 charts and return saved file paths."""
    paths = [
        plot_city_tier(df),
        plot_age_group(df),
        plot_annual_income(df),
        plot_primary_usage(df),
    ]
    print("Page 1 - Audience: saved", paths)
    return paths


if __name__ == "__main__":
    from data_preparation import prepare_data
    build_page(prepare_data())
