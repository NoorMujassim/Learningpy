"""Visualize appliance sales by city.

Creates two PNG files in the same folder:
- stacked_by_city.png : stacked bar chart of appliance counts by city
- appliance_share.png : pie chart of appliance totals

Usage: run with the same Python used for Data Cleaning.py
"""
from __future__ import annotations
import csv
import io
import os
from typing import List, Dict

RAW = """
Cities,AC,microwave,Refrigerator,WashingMachine,Grand Total
Ahmedabad,82,13,111,268,474
Bangalore,4,3,35,378,420
Chennai,2,9,92,335,438
Delhi,0,0,53,49,102
Gurgaon,0,0,12,223,235
Hyderabad,8,1,137,851,997
Mumbai,12,2,38,135,187
Pune,4,8,55,152,219
"""

APPLIANCE_FIELDS = ["AC", "microwave", "Refrigerator", "WashingMachine"]


def read_cleaned_csv(path: str) -> List[Dict[str, int]]:
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = []
            for r in reader:
                row = {"Cities": r["Cities"]}
                for a in APPLIANCE_FIELDS + ["Grand Total"]:
                    try:
                        row[a] = int(r.get(a, 0) or 0)
                    except ValueError:
                        row[a] = int(str(r.get(a, "0")).replace(",", ""))
                rows.append(row)
            return rows
    # fallback: parse embedded RAW
    f = io.StringIO(RAW.strip())
    reader = csv.DictReader(f)
    rows = []
    for r in reader:
        row = {"Cities": r["Cities"]}
        for a in APPLIANCE_FIELDS + ["Grand Total"]:
            row[a] = int((r.get(a, "0") or "0").replace(",", ""))
        rows.append(row)
    return rows


def make_charts(rows: List[Dict[str, int]], out_dir: str = "."):
    try:
        import matplotlib
        # force headless backend to avoid importing GUI toolkits like tkinter
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception as e:
        raise RuntimeError("matplotlib is required. Install with pip install matplotlib") from e

    cities = [r["Cities"] for r in rows]
    counts = {a: [r[a] for r in rows] for a in APPLIANCE_FIELDS}

    # Stacked bar chart
    fig, ax = plt.subplots(figsize=(10, 6))
    bottom = [0] * len(cities)
    colors = ["#4c72b0", "#dd8452", "#55a868", "#c44e52"]
    for i, a in enumerate(APPLIANCE_FIELDS):
        ax.bar(cities, counts[a], bottom=bottom, label=a, color=colors[i % len(colors)])
        bottom = [bottom[j] + counts[a][j] for j in range(len(cities))]

    ax.set_ylabel("Units")
    ax.set_title("Appliance units by city (stacked)")
    ax.legend()
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    stacked_path = os.path.join(out_dir, "stacked_by_city.png")
    plt.savefig(stacked_path, dpi=150)
    plt.close(fig)

    # Pie chart of appliance share
    totals = [sum(counts[a]) for a in APPLIANCE_FIELDS]
    fig2, ax2 = plt.subplots(figsize=(6, 6))
    ax2.pie(totals, labels=APPLIANCE_FIELDS, autopct="%1.1f%%", colors=colors)
    ax2.set_title("Share of total units by appliance")
    plt.tight_layout()
    pie_path = os.path.join(out_dir, "appliance_share.png")
    plt.savefig(pie_path, dpi=150)
    plt.close(fig2)

    print(f"Saved: {stacked_path}")
    print(f"Saved: {pie_path}")


def main():
    folder = os.path.dirname(__file__) or "."
    csv_path = os.path.join(folder, "cleaned_sales.csv")
    rows = read_cleaned_csv(csv_path)
    make_charts(rows, out_dir=folder)


if __name__ == "__main__":
    main()
