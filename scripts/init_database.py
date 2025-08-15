from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthsure.loaders import init_sqlite_from_csv


if __name__ == "__main__":
    init_sqlite_from_csv(
        PROJECT_ROOT / "data" / "sample_charge_codes.csv",
        PROJECT_ROOT / "data" / "healthsure.db",
        "charge_codes",
    )
    print("SQLite database created at data/healthsure.db")
