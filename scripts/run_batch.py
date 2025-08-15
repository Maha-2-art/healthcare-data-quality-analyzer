"""Scheduled batch runner for recurring healthcare data quality checks.

Example cron entry for daily 8 AM run:
0 8 * * * cd /path/to/healthsure && python scripts/run_batch.py
"""
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthsure.main import run_validation


if __name__ == "__main__":
    run_validation(
        input_type="csv",
        input_path=str(PROJECT_ROOT / "data" / "sample_charge_codes.csv"),
        output_dir=str(PROJECT_ROOT / "reports"),
        config_path=str(PROJECT_ROOT / "config" / "validation_rules.yaml"),
    )
