from pathlib import Path
from typing import Any

import yaml


CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "commands.yaml"


def load_commands() -> list[dict[str, Any]]:
    """Load and validate command definitions from the YAML configuration."""
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Command configuration not found: {CONFIG_PATH}")

    with CONFIG_PATH.open("r", encoding="utf-8-sig") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict) or not isinstance(data.get("commands"), list):
        raise ValueError("YAML must contain a 'commands' list.")

    commands = data["commands"]
    required_fields = ("name", "description", "command", "examples")
    for index, item in enumerate(commands, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Command #{index} must be a YAML mapping.")

        missing = [field for field in required_fields if field not in item]
        if missing:
            raise ValueError(f"Command #{index} is missing fields: {', '.join(missing)}")

        if not isinstance(item["examples"], list):
            raise ValueError(f"Command #{index} examples must be a list.")

    return commands


if __name__ == "__main__":
    loaded_commands = load_commands()
    print(f"Successfully loaded {len(loaded_commands)} commands:")
    for item in loaded_commands:
        print(f"- {item['name']}")
