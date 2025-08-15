import pandas as pd
from healthsure.reports import generate_department_summary, generate_quality_score


def test_department_summary_generates_metrics():
    df = pd.DataFrame([
        {"department": "Lab", "service_line": "Blood", "fee": 10},
        {"department": "Lab", "service_line": "Blood", "fee": 20},
    ])
    summary = generate_department_summary(df)
    assert summary.loc[0, "average_fee"] == 15
    assert summary.loc[0, "min_fee"] == 10
    assert summary.loc[0, "max_fee"] == 20


def test_quality_score_report_contains_expected_columns():
    df = pd.DataFrame([{"charge_code": "HC-1001"}, {"charge_code": "HC-1002"}])
    issues = pd.DataFrame([
        {"row_number": 2, "severity": "High"},
        {"row_number": 3, "severity": "Medium"},
    ])
    rules = {"quality_score": {"high_penalty": 5, "medium_penalty": 3, "low_penalty": 1}}
    score = generate_quality_score(df, issues, rules)
    assert "data_quality_score" in score.columns
    assert score.loc[0, "total_issues"] == 2
