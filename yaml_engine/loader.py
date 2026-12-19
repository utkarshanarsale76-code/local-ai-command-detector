
from pathlib import Path
from typing import Any

import yaml


CONFIG_PATH = (
    Path(__file__).resolve().parent.parent
    / "config"
    / "commands.yaml"
)


def load_commands() -> list[dict[str, Any]]:
    """Load and validate YAML command definitions."""

    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            f"Command configuration not found: {CONFIG_PATH}"
        )

    try:
        with CONFIG_PATH.open(
            "r",
            encoding="utf-8-sig"
        ) as file:
            data = yaml.safe_load(file)

    except yaml.YAMLError as error:
        raise ValueError(
            f"Invalid YAML configuration: {error}"
        ) from error

    if not isinstance(data, dict):
        raise ValueError(
            "YAML must contain a valid mapping."
        )

    commands = data.get("commands")

    if not isinstance(commands, list) or not commands:
        raise ValueError(
            "YAML must contain a non-empty 'commands' list."
        )

    required_fields = (
        "name",
        "action",
        "entity",
        "description",
        "command",
        "examples"
    )

    command_names = set()

    for index, item in enumerate(commands, start=1):

        if not isinstance(item, dict):
            raise ValueError(
                f"Command #{index} must be a YAML mapping."
            )

        missing = [
            field for field in required_fields
            if field not in item
        ]

        if missing:
            raise ValueError(
                f"Command #{index} is missing fields: "
                f"{', '.join(missing)}"
            )

        # Validate required string fields
        for field in (
            "name",
            "action",
            "entity",
            "description",
            "command"
        ):

            value = item[field]

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Command #{index} field '{field}' "
                    "must be a non-empty string."
                )

        # Validate unique command names
        command_name = item["name"]

        if command_name in command_names:
            raise ValueError(
                f"Duplicate command name: {command_name}"
            )

        command_names.add(command_name)

        # Validate examples
        examples = item["examples"]

        if not isinstance(examples, list) or not examples:
            raise ValueError(
                f"Command #{index} examples must be a non-empty list."
            )

        for example in examples:

            if not isinstance(example, str) or not example.strip():
                raise ValueError(
                    f"Command #{index} contains an invalid example."
                )

    return commands


if __name__ == "__main__":

    loaded_commands = load_commands()

    print(
        f"Successfully loaded {len(loaded_commands)} commands:"
    )

    for item in loaded_commands:
        print(
            f"- {item['name']} "
            f"| Action: {item['action']} "
            f"| Entity: {item['entity']}"
        )
