from pathlib import Path
import yaml


def load_rules(config_path: str | Path) -> dict:
    """Load validation rules from a YAML config file."""
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")
    with path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)
