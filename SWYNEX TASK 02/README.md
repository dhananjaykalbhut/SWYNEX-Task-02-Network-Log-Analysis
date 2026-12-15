# SWYNEX Security Analyst Internship
## Task 02 – Analyze Network Logs

### 1. Project Overview
This project analyzes a synthetic network log dataset to identify security events, summarize activity by asset, investigate alerts, and validate input data.

The project is developed using Python's built-in libraries.

### 2. Objectives
- Analyze network log records.
- Group events by asset.
- Summarize event severity and decisions.
- Identify events requiring further investigation.
- Review potential false positives.
- Validate input data using test cases.

### 3. Project Structure

```text
SWYNEX TASK 02/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
│
├── output/
│   ├── asset_summary.csv
│   ├── decision_summary.csv
│   ├── review_events.csv
│   ├── log_analysis.csv
│   └── validation-results.csv
│
├── Evidence/
│   ├── validation-all-tests.png
│   ├── asset-analysis.png
│   ├── network-investigation.png
│   ├── empty-test.csv
│   └── missing-column-test.csv
│
├── main.py
├── investigate.py
├── false_positive_analysis.py
├── validate.py
└── README.md
```

### 4. Tools and Technologies
- Python 3
- CSV module
- Operating System module
- Visual Studio Code
- Windows PowerShell

### 5. Dataset Information

Input file: `practice-data.csv`

Total records: 24

Total assets: 3

Assets:
- LAB-01
- LAB-02
- LAB-03

The dataset contains the following fields:
- event_id
- asset
- service
- severity
- event_type
- decision

### 6. Analysis Process

**Step 1 – Data Analysis**

The `main.py` script reads the network log dataset and generates:
- Asset-wise event summary.
- Decision summary.
- Events requiring review.

**Step 2 – Network Investigation**

The `investigate.py` script reviews the records and identifies events that require further verification.

**Step 3 – False Positive Analysis**

The `false_positive_analysis.py` script categorizes records for further investigation.

False positives are marked as unconfirmed because the supplied dataset does not contain ground-truth labels.

**Step 4 – Data Validation**

The `validate.py` script performs three validation tests:

| Test ID | Test Case | Expected Result |
|---|---|---|
| T01 | Normal input | Valid input |
| T02 | Empty input | Input file is empty |
| T03 | Missing column | Missing columns detected |

### 7. Validation Results

| Test ID | Observed Result | Status |
|---|---|---|
| T01 | Valid input: 24 records | PASS |
| T02 | Input file is empty | PASS |
| T03 | Missing event_type column | PASS |

Total tests: 3

Passed: 3

Failed: 0

### 8. Assumptions and Limitations

- The dataset is synthetic and intended for educational use.
- No production network or real user accounts were accessed.
- Severity levels are interpreted using the supplied dataset.
- A high-severity event is not automatically a confirmed security incident.
- False positives cannot be conclusively confirmed without additional evidence or ground-truth labels.
- The analysis is limited to the fields available in the supplied CSV file.

### 9. How to Run the Project

Open PowerShell in the project directory.

Run the following commands:

```powershell
py main.py
py investigate.py
py false_positive_analysis.py
py validate.py
```

Generated analysis and validation files are saved in the `output` directory.

### 10. Conclusion

This project demonstrates basic network log analysis, event categorization, investigation workflows, false-positive assessment, and input validation using Python.

All three validation tests passed successfully.

**Project:** SWYNEX Security Analyst Internship – Task 02  
**Status:** Completed analysis and validation