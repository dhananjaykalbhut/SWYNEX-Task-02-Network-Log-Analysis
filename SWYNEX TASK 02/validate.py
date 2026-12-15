import csv
import os

INPUT_DIR = "input"
INPUT_FILE = os.path.join(INPUT_DIR, "practice-data.csv")
TEMPLATE_FILE = os.path.join(INPUT_DIR, "validation-template.csv")

EVIDENCE = "Evidence"
OUTPUT = "output"

os.makedirs(EVIDENCE, exist_ok=True)
os.makedirs(OUTPUT, exist_ok=True)

REQUIRED_COLUMNS = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]

ALLOWED_SEVERITY = {"high", "medium", "low"}
ALLOWED_DECISION = {"allow", "deny", "review"}


def validate_file(path):

    if not os.path.exists(path):
        return False, "Input file missing"

    with open(path, "r", encoding="utf-8-sig") as file:

        content = file.read()

        if not content.strip():
            return False, "Input file is empty"

        file.seek(0)
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            return False, "CSV header missing"

        missing = set(REQUIRED_COLUMNS) - set(reader.fieldnames)

        if missing:
            return False, "Missing columns: " + str(sorted(missing))

        rows = list(reader)

        if not rows:
            return False, "Input file has no data records"

        for row in rows:

            severity = row["severity"].strip().lower()
            decision = row["decision"].strip().lower()

            if severity not in ALLOWED_SEVERITY:
                return False, "Invalid severity: " + row["severity"]

            if decision not in ALLOWED_DECISION:
                return False, "Invalid decision: " + row["decision"]

        event_ids = [row["event_id"] for row in rows]

        if len(event_ids) != len(set(event_ids)):
            return False, "Duplicate event IDs detected"

        return True, f"Valid input: {len(rows)} records"


# T01: NORMAL INPUT
test1 = validate_file(INPUT_FILE)


# T02: EMPTY INPUT
empty_file = os.path.join(EVIDENCE, "empty-test.csv")

with open(empty_file, "w", encoding="utf-8") as file:
    pass

test2 = validate_file(empty_file)


# T03: CONSTRAINT VIOLATION
constraint_file = os.path.join(EVIDENCE, "constraint-test.csv")

with open(constraint_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)
    writer.writerow(REQUIRED_COLUMNS)

    writer.writerow([
        "EVENT-TEST-001",
        "LAB-01",
        "SSH",
        "critical",
        "login",
        "review"
    ])

test3 = validate_file(constraint_file)


# PREPARE RESULTS
tests = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "Valid input",
        "observed": test1[1],
        "pass_fail": "PASS" if test1[0] else "FAIL",
        "evidence": "validation-all-tests.png"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "Input file is empty",
        "observed": test2[1],
        "pass_fail": "PASS" if test2[1] == "Input file is empty" else "FAIL",
        "evidence": "empty-test.csv"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Invalid severity: critical",
        "observed": test3[1],
        "pass_fail": "PASS" if test3[1] == "Invalid severity: critical" else "FAIL",
        "evidence": "constraint-test.csv"
    }
]


# DISPLAY RESULTS
print("\nNETWORK LOG VALIDATION")
print("-" * 40)

for result in tests:

    print(f"\n{result['test_id']}: {result['pass_fail']}")
    print("Test:", result["test_case"])
    print("Expected:", result["expected"])
    print("Observed:", result["observed"])


# SAVE VALIDATION RESULTS
fieldnames = [
    "test_id",
    "test_case",
    "expected",
    "observed",
    "pass_fail",
    "evidence"
]

for path in [os.path.join(OUTPUT, "validation-results.csv"),
             TEMPLATE_FILE]:

    with open(path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tests)


# FINAL SUMMARY
passed = sum(
    1 for result in tests
    if result["pass_fail"] == "PASS"
)

failed = len(tests) - passed

print("\n" + "-" * 40)
print("Total Tests:", len(tests))
print("Passed:", passed)
print("Failed:", failed)

print("\nOutput saved: output/validation-results.csv")
print("Official template updated successfully!")
print("\nVALIDATION COMPLETED")