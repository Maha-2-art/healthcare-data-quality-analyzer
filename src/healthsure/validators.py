from datetime import datetime
import pandas as pd


def _issue(row_index: int, charge_code: str, rule: str, severity: str, message: str) -> dict:
    return {
        "row_number": row_index + 2,
        "charge_code": charge_code,
        "rule": rule,
        "severity": severity,
        "message": message,
    }


def validate_required_columns(df: pd.DataFrame, rules: dict) -> None:
    required = set(rules.get("required_columns", []))
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")


def validate_records(df: pd.DataFrame, rules: dict) -> pd.DataFrame:
    """Apply business rules and return a validation issue report."""
    validate_required_columns(df, rules)
    issues: list[dict] = []
    severity = rules.get("severity", {})
    prefix = rules.get("naming_standard", {}).get("charge_code_prefix", "HC-")
    stale_days = int(rules.get("stale_review_days", 365))
    today = pd.Timestamp(datetime.today().date())

    duplicates = df[df["charge_code"].duplicated(keep=False)]
    for idx, row in duplicates.iterrows():
        issues.append(_issue(idx, row.get("charge_code", ""), "duplicate_charge_code", severity.get("duplicate_charge_code", "Medium"), "Duplicate charge code found."))

    for idx, row in df.iterrows():
        charge_code = str(row.get("charge_code", ""))
        fee = row.get("fee")
        description = row.get("description")
        review_date = row.get("review_date")

        if pd.isna(fee) or str(fee).strip() == "":
            issues.append(_issue(idx, charge_code, "missing_fee", severity.get("missing_fee", "High"), "Fee value is missing."))
        else:
            try:
                if float(fee) < 0:
                    issues.append(_issue(idx, charge_code, "negative_fee", severity.get("negative_fee", "High"), "Fee value cannot be negative."))
            except ValueError:
                issues.append(_issue(idx, charge_code, "missing_fee", severity.get("missing_fee", "High"), "Fee value is not numeric."))

        if pd.isna(description) or str(description).strip() == "":
            issues.append(_issue(idx, charge_code, "blank_description", severity.get("blank_description", "Medium"), "Description is blank."))

        if not charge_code.startswith(prefix):
            issues.append(_issue(idx, charge_code, "naming_standard_issue", severity.get("naming_standard_issue", "Low"), f"Charge code must start with {prefix}."))

        parsed_date = pd.to_datetime(review_date, errors="coerce")
        if pd.isna(parsed_date):
            issues.append(_issue(idx, charge_code, "stale_review_date", severity.get("stale_review_date", "Medium"), "Review date is missing or invalid."))
        elif (today - parsed_date).days > stale_days:
            issues.append(_issue(idx, charge_code, "stale_review_date", severity.get("stale_review_date", "Medium"), "Review date is stale."))

    return pd.DataFrame(issues, columns=["row_number", "charge_code", "rule", "severity", "message"])
