from pathlib import Path
import pandas as pd


def generate_department_summary(df: pd.DataFrame) -> pd.DataFrame:
    clean = df.copy()
    clean["fee"] = pd.to_numeric(clean["fee"], errors="coerce")
    summary = (
        clean.groupby(["department", "service_line"], dropna=False)["fee"]
        .agg(total_records="count", average_fee="mean", min_fee="min", max_fee="max")
        .reset_index()
    )
    return summary.round({"average_fee": 2, "min_fee": 2, "max_fee": 2})


def generate_quality_score(df: pd.DataFrame, issues: pd.DataFrame, rules: dict) -> pd.DataFrame:
    penalties = rules.get("quality_score", {"high_penalty": 5, "medium_penalty": 3, "low_penalty": 1})
    total_records = len(df)
    high = int((issues["severity"] == "High").sum()) if not issues.empty else 0
    medium = int((issues["severity"] == "Medium").sum()) if not issues.empty else 0
    low = int((issues["severity"] == "Low").sum()) if not issues.empty else 0
    penalty = high * penalties.get("high_penalty", 5) + medium * penalties.get("medium_penalty", 3) + low * penalties.get("low_penalty", 1)
    max_score = max(total_records * 10, 1)
    score = max(0, round(100 - (penalty / max_score * 100), 2))
    records_with_issues = int(issues["row_number"].nunique()) if not issues.empty else 0

    return pd.DataFrame([
        {
            "total_records": total_records,
            "records_with_issues": records_with_issues,
            "total_issues": len(issues),
            "high_severity_issues": high,
            "medium_severity_issues": medium,
            "low_severity_issues": low,
            "data_quality_score": score,
        }
    ])


def write_reports(df: pd.DataFrame, issues: pd.DataFrame, rules: dict, output_dir: str | Path) -> dict:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    department_summary = generate_department_summary(df)
    quality_score = generate_quality_score(df, issues, rules)

    paths = {
        "validation_report": output / "validation_report.csv",
        "department_summary": output / "department_summary.csv",
        "quality_score_report": output / "quality_score_report.csv",
    }

    issues.to_csv(paths["validation_report"], index=False)
    department_summary.to_csv(paths["department_summary"], index=False)
    quality_score.to_csv(paths["quality_score_report"], index=False)
    return paths
