
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from yaml_engine.loader import load_commands


def test_load_commands_returns_list():
    commands = load_commands()
    assert isinstance(commands, list)


def test_load_commands_not_empty():
    commands = load_commands()
    assert len(commands) > 0


def test_commands_have_required_fields():
    commands = load_commands()

    required_fields = [
        "name",
        "description",
        "command",
        "examples"
    ]

    for item in commands:
        for field in required_fields:
            assert field in item


def test_command_names_are_unique():
    commands = load_commands()

    names = [item["name"] for item in commands]

    assert len(names) == len(set(names))
