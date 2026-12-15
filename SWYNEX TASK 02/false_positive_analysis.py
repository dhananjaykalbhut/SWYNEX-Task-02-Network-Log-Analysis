import csv
from collections import defaultdict

input_file = "Input/practice-data.csv"
output_file = "Output/false_positive_analysis.csv"

asset_groups = defaultdict(list)

with open(input_file, encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        asset_groups[row["asset"]].append(row)

results = []

for asset, events in sorted(asset_groups.items()):

    print("\nASSET:", asset)
    print("-" * 50)

    for row in events:

        if row["decision"] == "review":
            status = "INVESTIGATION_REQUIRED"

        elif row["severity"] == "high":
            status = "HIGH_SEVERITY_REVIEW"

        else:
            status = "NO_ADDITIONAL_EVIDENCE"

        result = {
            "event_id": row["event_id"],
            "asset": asset,
            "service": row["service"],
            "severity": row["severity"],
            "event_type": row["event_type"],
            "decision": row["decision"],
            "analysis_status": status,
            "false_positive": "UNCONFIRMED"
        }

        results.append(result)

        print(
            row["event_id"],
            "|",
            row["severity"],
            "|",
            row["event_type"],
            "|",
            status
        )

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

print("\nTotal assets:", len(asset_groups))
print("Total analyzed events:", len(results))
print("Confirmed false positives: 0")
print("Unconfirmed: All events")
print("\nSaved:", output_file)