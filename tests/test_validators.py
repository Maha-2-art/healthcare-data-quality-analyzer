import pandas as pd
from healthsure.validators import validate_records


def sample_rules():
    return {
        "required_columns": ["charge_code", "department", "service_line", "fee", "description", "review_date"],
        "stale_review_days": 365,
        "naming_standard": {"charge_code_prefix": "HC-"},
        "severity": {
            "duplicate_charge_code": "Medium",
            "missing_fee": "High",
            "negative_fee": "High",
            "blank_description": "Medium",
            "naming_standard_issue": "Low",
            "stale_review_date": "Medium",
        },
    }


def test_detects_duplicate_charge_codes():
    df = pd.DataFrame([
        {"charge_code": "HC-1001", "department": "Lab", "service_line": "Blood", "fee": 10, "description": "Test", "review_date": "2026-01-01"},
        {"charge_code": "HC-1001", "department": "Lab", "service_line": "Blood", "fee": 10, "description": "Test", "review_date": "2026-01-01"},
    ])
    issues = validate_records(df, sample_rules())
    assert "duplicate_charge_code" in issues["rule"].tolist()


def test_detects_negative_fee():
    df = pd.DataFrame([
        {"charge_code": "HC-1002", "department": "Pharmacy", "service_line": "Medication", "fee": -5, "description": "Med", "review_date": "2026-01-01"}
    ])
    issues = validate_records(df, sample_rules())
    assert "negative_fee" in issues["rule"].tolist()


def test_detects_blank_description():
    df = pd.DataFrame([
        {"charge_code": "HC-1003", "department": "Outpatient", "service_line": "Consult", "fee": 20, "description": "", "review_date": "2026-01-01"}
    ])
    issues = validate_records(df, sample_rules())
    assert "blank_description" in issues["rule"].tolist()


def test_detects_naming_standard_issue():
    df = pd.DataFrame([
        {"charge_code": "RAD-1004", "department": "Radiology", "service_line": "X-Ray", "fee": 50, "description": "X-Ray", "review_date": "2026-01-01"}
    ])
    issues = validate_records(df, sample_rules())
    assert "naming_standard_issue" in issues["rule"].tolist()
