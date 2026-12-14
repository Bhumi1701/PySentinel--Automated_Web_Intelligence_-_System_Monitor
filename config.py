import json
import os


DEFAULT_CONFIG_PATH = "config.json"


def load_config(config_path=DEFAULT_CONFIG_PATH):
    """Load monitoring settings and thresholds from a JSON file."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"Config file '{config_path}' not found. Please create it before running PySentinel."
        )

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)