from pathlib import Path
import sqlite3
import pandas as pd


def load_csv(input_path: str | Path) -> pd.DataFrame:
    path = Path(input_path)
    if not path.exists():
        raise FileNotFoundError(f"Input CSV not found: {path}")
    return pd.read_csv(path)


def init_sqlite_from_csv(csv_path: str | Path, db_path: str | Path, table_name: str = "charge_codes") -> None:
    df = load_csv(csv_path)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)


def load_sqlite(db_path: str | Path, table_name: str = "charge_codes") -> pd.DataFrame:
    path = Path(db_path)
    if not path.exists():
        raise FileNotFoundError(f"SQLite database not found: {path}")
    with sqlite3.connect(path) as conn:
        return pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
