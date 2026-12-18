"""
dashboard.py
Task 6 – Final Output.
Orchestrates all pages, exports the cleaned CSV, and assembles a summary dashboard image.
Uses: ev_adoption_analysis_dataset_4000.csv
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os

from data_preparation import prepare_data
from page1_audience import build_page as page1
from page2_motivation import build_page as page2
from page3_vehicle import build_page as page3
from page4_market_trends import build_page as page4

CLEAN_CSV = "output/ev_data_clean.csv"
DASHBOARD_PATH = "output/dashboard_summary.png"


def export_clean_csv(df) -> str:
    """Export the cleaned DataFrame to CSV."""
    os.makedirs("output", exist_ok=True)
    df.to_csv(CLEAN_CSV, index=False)
    print(f"Cleaned dataset exported -> {CLEAN_CSV}")
    return CLEAN_CSV


def build_summary_dashboard(all_paths: list) -> str:
    """
    Assemble one representative chart from each page into a 2x2 summary figure.
    Picks the first chart from each page.
    """
    page_titles = [
        "Page 1: Audience",
        "Page 2: Motivation to Buy",
        "Page 3: Vehicle Analysis",
        "Page 4: Market Trends",
    ]
    representatives = [paths[0] for paths in all_paths]

    fig, axes = plt.subplots(2, 2, figsize=(18, 14))
    fig.suptitle("EV Data Insights Dashboard", fontsize=20, fontweight="bold", y=1.01)

    for ax, img_path, title in zip(axes.flat, representatives, page_titles):
        img = mpimg.imread(img_path)
        ax.imshow(img)
        ax.set_title(title, fontsize=13, fontweight="bold", pad=8)
        ax.axis("off")

    plt.tight_layout()
    os.makedirs("output", exist_ok=True)
    fig.savefig(DASHBOARD_PATH, bbox_inches="tight", dpi=150)
    plt.close(fig)
    print(f"Dashboard summary saved -> {DASHBOARD_PATH}")
    return DASHBOARD_PATH


def run():
    # --- Task 1: Data Preparation ---
    df = prepare_data()

    # --- Task 6a: Export cleaned CSV ---
    export_clean_csv(df)

    # --- Tasks 2-5: Build all visualisation pages ---
    p1 = page1(df)
    p2 = page2(df)
    p3 = page3(df)
    p4 = page4(df)

    # --- Task 6b: Build summary dashboard ---
    build_summary_dashboard([p1, p2, p3, p4])

    total = len(p1) + len(p2) + len(p3) + len(p4)
    print(f"\nAll done! {total} charts generated across 4 pages.")
    print(f"Cleaned CSV : {CLEAN_CSV}")
    print(f"Dashboard   : {DASHBOARD_PATH}")


if __name__ == "__main__":
    run()
