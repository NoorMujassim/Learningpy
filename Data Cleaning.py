"""Data Cleaning and analysis for appliance sales by city.

This script embeds the small dataset you provided, parses and "cleans" it
(convert to integers, validate totals), computes summary statistics and
prints human-readable insights. It also writes a cleaned CSV `cleaned_sales.csv`.

Run: python "d:/Python/Data Cleaning.py"
"""
from __future__ import annotations
import csv
import io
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
Grand Total,112,36,533,2391,3072
"""

APPLIANCE_FIELDS = ["AC", "microwave", "Refrigerator", "WashingMachine"]


def parse_data(raw: str) -> List[Dict[str, object]]:
    f = io.StringIO(raw.strip())
    reader = csv.DictReader(f)
    rows = []
    for r in reader:
        # normalize empty strings to 0 and convert numeric fields to int
        row = {k: v.strip() for k, v in r.items()}
        # convert appliance counts
        for a in APPLIANCE_FIELDS + ["Grand Total"]:
            val = row.get(a, "")
            if val == "" or val is None:
                row[a] = 0
            else:
                try:
                    row[a] = int(val)
                except ValueError:
                    # remove commas if any and retry
                    row[a] = int(val.replace(",", ""))
        rows.append(row)
    return rows


def validate_and_split(rows: List[Dict[str, object]]):
    # Last row may be the totals row labeled 'Grand Total' in Cities
    last = rows[-1]
    total_row_label = last["Cities"]
    totals_row = None
    city_rows = rows
    if total_row_label.lower().strip() in ("grand total", "total"):
        totals_row = last
        city_rows = rows[:-1]
    return city_rows, totals_row


def analyze(city_rows: List[Dict[str, object]], totals_row: Dict[str, object] | None):
    total_by_appliance = {a: 0 for a in APPLIANCE_FIELDS}
    totals_check = 0
    for r in city_rows:
        for a in APPLIANCE_FIELDS:
            total_by_appliance[a] += r[a]
        totals_check += r["Grand Total"]

    provided_totals = None
    if totals_row:
        provided_totals = {a: totals_row[a] for a in APPLIANCE_FIELDS}
        provided_grand = totals_row["Grand Total"]
    else:
        provided_grand = None

    # city shares and top appliances per city
    cities_summary = []
    for r in city_rows:
        city = r["Cities"]
        grand = r["Grand Total"]
        # dominant appliance
        dominant = max(APPLIANCE_FIELDS, key=lambda a: r[a])
        cities_summary.append({"city": city, "grand": grand, "dominant": dominant, **{a: r[a] for a in APPLIANCE_FIELDS}})

    # top cities by grand total
    top_cities = sorted(cities_summary, key=lambda x: x["grand"], reverse=True)

    # For each appliance, find the city contributing the largest share
    appliance_leaders = {}
    for a in APPLIANCE_FIELDS:
        leader = max(city_rows, key=lambda r: r[a])
        appliance_leaders[a] = {"city": leader["Cities"], "count": leader[a], "share_of_appliance": leader[a] / total_by_appliance[a] if total_by_appliance[a] else 0}

    results = {
        "total_by_appliance": total_by_appliance,
        "totals_check": totals_check,
        "provided_totals": provided_totals,
        "provided_grand": provided_grand,
        "cities_summary": cities_summary,
        "top_cities": top_cities,
        "appliance_leaders": appliance_leaders,
    }
    return results


def print_insights(results: dict):
    total_by_appliance = results["total_by_appliance"]
    grand_sum = results["totals_check"]
    print("\n=== SUMMARY ===")
    print(f"Total (sum of city Grand Totals): {grand_sum}")
    if results["provided_grand"] is not None:
        print(f"Provided grand total row: {results['provided_grand']}")
    print("Appliance totals:")
    for a, v in total_by_appliance.items():
        pct = v / grand_sum * 100 if grand_sum else 0
        print(f" - {a}: {v} ({pct:.1f}% of all units)")

    print("\nTop cities by Grand Total:")
    for idx, c in enumerate(results["top_cities"][:5], 1):
        pct = c["grand"] / grand_sum * 100 if grand_sum else 0
        print(f" {idx}. {c['city']}: {c['grand']} ({pct:.1f}% of total) - dominant appliance: {c['dominant']}")

    print("\nAppliance leaders (city contributing the most for each appliance):")
    for a, info in results["appliance_leaders"].items():
        print(f" - {a}: {info['city']} with {info['count']} units ({info['share_of_appliance']*100:.1f}% of {a} total)")

    # Observations / Insights
    print("\n=== INSIGHTS ===")
    # Big observation: WashingMachine dominates overall
    wm = total_by_appliance["WashingMachine"]
    wm_share = wm / grand_sum * 100 if grand_sum else 0
    print(f"Washing machines account for {wm_share:.1f}% of all recorded units ({wm}/{grand_sum}).\nThis indicates the dataset is heavily weighted toward WashingMachine sales/stock.")

    # Hyderabad is the largest city contributor
    top_city = results["top_cities"][0]
    top_city_share = top_city["grand"] / grand_sum * 100 if grand_sum else 0
    print(f"{top_city['city']} is the largest contributor: {top_city['grand']} units ({top_city_share:.1f}% of total).\nNotably, {top_city['city']} has {top_city['dominant']} as the dominant appliance there.")

    # Recommend follow-ups
    print("\nRecommendations:")
    print(" - Investigate why WashingMachine dominates: is this stock, sales, or data capture bias?\n - If planning promotions or inventory, prioritize WashingMachine in Hyderabad (largest single-city share).\n - Validate source data: small counts for AC and microwave suggest those categories may be under-reported or less relevant in this dataset.")


def write_clean_csv(city_rows: List[Dict[str, object]], out_path: str = "cleaned_sales.csv"):
    fieldnames = ["Cities"] + APPLIANCE_FIELDS + ["Grand Total"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in city_rows:
            writer.writerow({k: r.get(k, 0) for k in fieldnames})


def main():
    rows = parse_data(RAW)
    city_rows, totals_row = validate_and_split(rows)
    results = analyze(city_rows, totals_row)
    print_insights(results)
    write_clean_csv(city_rows)
    print("\nCleaned per-city CSV written to: cleaned_sales.csv")


if __name__ == "__main__":
    main()
