import argparse
from pathlib import Path
from .config import load_rules
from .loaders import load_csv, load_sqlite, init_sqlite_from_csv
from .logger import setup_logger
from .reports import write_reports
from .validators import validate_records


def run_validation(input_type: str, input_path: str, output_dir: str, config_path: str, table_name: str = "charge_codes") -> dict:
    logger = setup_logger()
    rules = load_rules(config_path)

    if input_type == "csv":
        logger.info("Loading records from CSV: %s", input_path)
        df = load_csv(input_path)
    elif input_type == "sqlite":
        logger.info("Loading records from SQLite database: %s", input_path)
        df = load_sqlite(input_path, table_name=table_name)
    else:
        raise ValueError("input_type must be 'csv' or 'sqlite'")

    logger.info("Loaded %s records", len(df))
    issues = validate_records(df, rules)
    logger.info("Validation completed with %s issue(s)", len(issues))
    paths = write_reports(df, issues, rules, output_dir)
    logger.info("Reports written to %s", Path(output_dir).resolve())
    return {name: str(path) for name, path in paths.items()}


def main() -> None:
    parser = argparse.ArgumentParser(description="HealthSure Healthcare Data Quality Analyzer")
    parser.add_argument("--input-type", choices=["csv", "sqlite"], default="csv", help="Input source type")
    parser.add_argument("--input", default="data/sample_charge_codes.csv", help="CSV file or SQLite database path")
    parser.add_argument("--output", default="reports", help="Output report directory")
    parser.add_argument("--config", default="config/validation_rules.yaml", help="Validation rules YAML path")
    parser.add_argument("--table", default="charge_codes", help="SQLite table name")
    parser.add_argument("--init-db", action="store_true", help="Create a SQLite database from the sample CSV before running")
    parser.add_argument("--db-path", default="data/healthsure.db", help="SQLite database path for --init-db")
    args = parser.parse_args()

    input_path = args.input
    input_type = args.input_type

    if args.init_db:
        init_sqlite_from_csv(args.input, args.db_path, args.table)
        input_path = args.db_path
        input_type = "sqlite"

    run_validation(input_type, input_path, args.output, args.config, args.table)


if __name__ == "__main__":
    main()
