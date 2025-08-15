from pathlib import Path
import pandas as pd
from healthsure.loaders import init_sqlite_from_csv, load_sqlite


def test_sqlite_loader_reads_records(tmp_path):
    csv_path = tmp_path / "sample.csv"
    db_path = tmp_path / "sample.db"
    pd.DataFrame([{
        "charge_code": "HC-1001",
        "department": "Lab",
        "service_line": "Blood",
        "fee": 25,
        "description": "Blood test",
        "review_date": "2026-01-01",
    }]).to_csv(csv_path, index=False)
    init_sqlite_from_csv(csv_path, db_path)
    df = load_sqlite(db_path)
    assert len(df) == 1
    assert df.loc[0, "charge_code"] == "HC-1001"
