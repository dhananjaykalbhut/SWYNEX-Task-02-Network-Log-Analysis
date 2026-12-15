import csv
import os
from collections import defaultdict, Counter

print("=" * 55)
print("SWYNEX SECURITY ANALYST INTERNSHIP")
print("TASK 02 - NETWORK LOG ANALYSIS")
print("=" * 55)

INPUT_FILE = "Input/practice-data.csv"
OUTPUT_DIR = "Output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Required columns
required_columns = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]

# Check input file
if not os.path.exists(INPUT_FILE):
    print("ERROR: Input file not found!")
    raise SystemExit(1)

# Read CSV
with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    if not reader.fieldnames:
        print("ERROR: CSV has no header!")
        raise SystemExit(1)

    missing = set(required_columns) - set(reader.fieldnames)

    if missing:
        print("ERROR: Missing columns:", missing)
        raise SystemExit(1)

    logs = list(reader)

if not logs:
    print("ERROR: Input file is empty!")
    raise SystemExit(1)

print("\nDATASET OVERVIEW")
print("-" * 55)

print("Total Events:", len(logs))

assets = set(row["asset"] for row in logs)
print("Total Assets:", len(assets))

# Asset-wise analysis
asset_data = defaultdict(list)

for row in logs:
    asset_data[row["asset"]].append(row)

print("\nASSET-WISE ANALYSIS")
print("-" * 55)

asset_summary = []

for asset, events in sorted(asset_data.items()):

    severity_count = Counter(
        row["severity"].lower() for row in events
    )

    summary = {
        "asset": asset,
        "total_events": len(events),
        "high_severity": severity_count["high"],
        "medium_severity": severity_count["medium"],
        "low_severity": severity_count["low"]
    }

    asset_summary.append(summary)

    print(summary)

# Decision analysis
print("\nDECISION ANALYSIS")
print("-" * 55)

decision_data = defaultdict(Counter)

for row in logs:
    decision_data[row["asset"]][row["decision"].lower()] += 1

decision_summary = []

for asset, decisions in sorted(decision_data.items()):
    for decision, count in sorted(decisions.items()):

        decision_summary.append({
            "asset": asset,
            "decision": decision,
            "event_count": count
        })

        print(asset, decision, count)

# Events requiring review
review_events = [
    row for row in logs
    if row["decision"].lower() == "review"
]

print("\nEVENTS REQUIRING REVIEW")
print("-" * 55)

print("Total Review Events:", len(review_events))

# Save asset summary
with open(
    OUTPUT_DIR + "/asset_summary.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=asset_summary[0].keys()
    )

    writer.writeheader()
    writer.writerows(asset_summary)

# Save decision summary
with open(
    OUTPUT_DIR + "/decision_summary.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["asset", "decision", "event_count"]
    )

    writer.writeheader()
    writer.writerows(decision_summary)

# Save review events
with open(
    OUTPUT_DIR + "/review_events.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=required_columns
    )

    writer.writeheader()
    writer.writerows(review_events)

print("\nSUCCESS: NETWORK LOG ANALYSIS COMPLETED")

print("Output files:")
print("1. asset_summary.csv")
print("2. decision_summary.csv")
print("3. review_events.csv")
print("=" * 55)