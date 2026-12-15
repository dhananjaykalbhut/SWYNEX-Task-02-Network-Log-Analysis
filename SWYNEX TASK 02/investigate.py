import csv
import os

input_file = "Input/practice-data.csv"
output_file = "Output/log_analysis.csv"

os.makedirs("Output", exist_ok=True)

analysis = []

with open(input_file, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:

        severity = row["severity"].lower()
        decision = row["decision"].lower()

        if decision == "review":
            status = "REVIEW_REQUIRED"
            reason = "Recorded decision requires investigation"

        elif severity == "high":
            status = "VERIFY_HIGH_SEVERITY"
            reason = "High severity requires supporting evidence"

        else:
            status = "RECORDED_DECISION"
            reason = "No confirmed false-positive evidence available"

        analysis.append({
            "event_id": row["event_id"],
            "asset": row["asset"],
            "service": row["service"],
            "severity": row["severity"],
            "event_type": row["event_type"],
            "decision": row["decision"],
            "analyst_status": status,
            "analyst_reason": reason,
            "false_positive_confirmed": "NO"
        })

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=analysis[0].keys()
    )

    writer.writeheader()
    writer.writerows(analysis)

print("=" * 50)
print("NETWORK LOG INVESTIGATION")
print("=" * 50)

print("Total investigated:", len(analysis))

print("Review required:",
      sum(x["analyst_status"] == "REVIEW_REQUIRED"
          for x in analysis))

print("High severity verification:",
      sum(x["analyst_status"] == "VERIFY_HIGH_SEVERITY"
          for x in analysis))

print("\nOutput saved:", output_file)
print("Investigation completed!")