# HealthSure - Healthcare Data Quality Analyzer

HealthSure is a Python-based healthcare data quality project that validates hospital charge-code records using configurable business rules. It supports multiple input options including CSV files, SQLite database tables, REST API payloads, and scheduled batch execution.

The project is designed to look and run like a maintainable internal data quality tool used by software, data, and operations teams.

## Key Features

- CSV-based data validation
- SQLite database ingestion
- Flask REST API validation endpoint
- Scheduled batch runner
- Config-driven validation rules using YAML
- Reusable business rule validation logic
- Severity-based issue classification
- Automated validation reports
- Department-level fee summary reports
- Data quality score report
- Logging for batch and CLI runs
- Pytest test coverage

## Tech Stack

- Python
- Pandas
- SQL / SQLite
- Flask REST API
- PyYAML
- CSV processing
- Pytest
- Logging

## Project Structure

```text
healthsure-healthcare-data-quality-analyzer/
├── config/
│   └── validation_rules.yaml
├── data/
│   └── sample_charge_codes.csv
├── docs/
│   └── data_dictionary.csv
├── logs/
├── reports/
├── scripts/
│   ├── init_database.py
│   └── run_batch.py
├── src/
│   └── healthsure/
│       ├── api.py
│       ├── config.py
│       ├── loaders.py
│       ├── logger.py
│       ├── main.py
│       ├── reports.py
│       └── validators.py
├── tests/
├── requirements.txt
└── README.md
```

## Input Data

The sample dataset contains hospital charge-code records with fields such as:

- charge_code
- department
- service_line
- fee
- description
- review_date

## Validation Rules

HealthSure checks for:

- Duplicate charge codes
- Missing fee values
- Negative fee values
- Blank descriptions
- Charge-code naming standard issues
- Stale review dates

Rules and severity levels are managed in:

```text
config/validation_rules.yaml
```

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

For local imports during testing, run commands from the project root and set:

```bash
set PYTHONPATH=src
```

On Mac/Linux:

```bash
export PYTHONPATH=src
```

### 2. Run validation from CSV

```bash
python -m healthsure.main --input-type csv --input data/sample_charge_codes.csv --output reports --config config/validation_rules.yaml
```

### 3. Create and validate SQLite database input

```bash
python scripts/init_database.py
python -m healthsure.main --input-type sqlite --input data/healthsure.db --table charge_codes --output reports --config config/validation_rules.yaml
```

Or create the database and validate it in one command:

```bash
python -m healthsure.main --init-db --input data/sample_charge_codes.csv --db-path data/healthsure.db --output reports --config config/validation_rules.yaml
```

### 4. Run scheduled batch validation

```bash
python scripts/run_batch.py
```

Example cron schedule for daily 8 AM execution:

```bash
0 8 * * * cd /path/to/healthsure-healthcare-data-quality-analyzer && python scripts/run_batch.py
```

### 5. Run the Flask API

```bash
python -m healthsure.api
```

Health check:

```bash
GET http://127.0.0.1:5000/health
```

Validate JSON records:

```bash
POST http://127.0.0.1:5000/validate
```

Sample request body:

```json
{
  "records": [
    {
      "charge_code": "HC-1001",
      "department": "Cardiology",
      "service_line": "ECG",
      "fee": 150,
      "description": "Electrocardiogram test",
      "review_date": "2026-02-10"
    }
  ]
}
```

## Generated Reports

After running validation, the following files are generated in the `reports/` folder:

```text
validation_report.csv
```

Lists all validation issues with rule name, severity, row number, charge code, and issue message.

```text
department_summary.csv
```

Summarizes average, minimum, and maximum fee values by department and service line.

```text
quality_score_report.csv
```

Provides total records, issue counts, severity counts, and an overall data quality score.

## Run Tests

```bash
pytest
```

## Resume Summary

HealthSure is a healthcare data quality system built with Python, Pandas, SQL-style processing, SQLite, Flask APIs, configurable validation rules, logging, and automated reporting. It validates hospital charge-code records, detects data quality issues, classifies issue severity, generates reconciliation reports, and supports CSV, database, API, and scheduled batch workflows.

## Resume Bullets

- Designed and developed a Python-based healthcare data quality system with CSV ingestion, SQLite database input, Flask API validation endpoints, config-driven business rules, and scheduled batch execution.
- Implemented reusable validation logic to detect duplicate charge codes, missing fees, negative charges, blank descriptions, naming standard issues, and stale review dates with severity-based classification.
- Automated validation reports, department-level summaries, quality score reporting, logging, and data dictionary documentation to improve maintainability and repeatable review workflows.
