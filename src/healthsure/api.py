from pathlib import Path
from flask import Flask, jsonify, request
import pandas as pd
from .config import load_rules
from .reports import generate_department_summary, generate_quality_score
from .validators import validate_records

app = Flask(__name__)
DEFAULT_CONFIG = Path("config/validation_rules.yaml")


@app.get("/health")
def health_check():
    return jsonify({"status": "ok", "service": "HealthSure API"})


@app.post("/validate")
def validate_payload():
    """Validate JSON records sent as a list of objects."""
    payload = request.get_json(silent=True)
    if not payload or "records" not in payload:
        return jsonify({"error": "Request body must contain a 'records' list."}), 400

    df = pd.DataFrame(payload["records"])
    rules = load_rules(payload.get("config_path", DEFAULT_CONFIG))
    issues = validate_records(df, rules)
    quality = generate_quality_score(df, issues, rules)
    summary = generate_department_summary(df)

    return jsonify({
        "total_records": len(df),
        "total_issues": len(issues),
        "issues": issues.to_dict(orient="records"),
        "quality_score": quality.to_dict(orient="records")[0],
        "department_summary": summary.to_dict(orient="records"),
    })


@app.get("/reports/quality-score")
def get_quality_score_report():
    report_path = Path("reports/quality_score_report.csv")
    if not report_path.exists():
        return jsonify({"error": "quality_score_report.csv not found. Run validation first."}), 404
    return jsonify(pd.read_csv(report_path).to_dict(orient="records"))


if __name__ == "__main__":
    app.run(debug=True)
