
import sys
import tempfile
from pathlib import Path

import pytest
import yaml

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import yaml_engine.loader as loader
from yaml_engine.loader import load_commands


def valid_command(
    name="SHOW_VENDORS",
    action="SHOW",
    entity="VENDORS",
    description="Show vendors",
    command="vendor list",
    examples=None
):
    """Return a valid command definition."""

    return {
        "name": name,
        "action": action,
        "entity": entity,
        "description": description,
        "command": command,
        "examples": examples or ["Show vendors"]
    }


def create_yaml_file(monkeypatch, commands):
    """Create a temporary YAML configuration."""

    file_path = Path(tempfile.mktemp(suffix=".yaml"))

    file_path.write_text(
        yaml.safe_dump(
            {"commands": commands},
            allow_unicode=True
        ),
        encoding="utf-8"
    )

    monkeypatch.setattr(
        loader,
        "CONFIG_PATH",
        file_path
    )

    return file_path


# Basic loader tests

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
        "action",
        "entity",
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


# Command validation tests

def test_duplicate_command_names_are_rejected(monkeypatch):
    commands = [
        valid_command(name="SHOW_VENDORS"),
        valid_command(name="SHOW_VENDORS")
    ]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="Duplicate command name"):
        load_commands()


def test_empty_command_name_is_rejected(monkeypatch):
    commands = [
        valid_command(name="")
    ]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="non-empty string"):
        load_commands()


def test_empty_action_is_rejected(monkeypatch):
    commands = [
        valid_command(action="")
    ]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="non-empty string"):
        load_commands()


def test_empty_entity_is_rejected(monkeypatch):
    commands = [
        valid_command(entity="")
    ]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="non-empty string"):
        load_commands()


def test_missing_action_is_rejected(monkeypatch):
    command = valid_command()
    del command["action"]

    create_yaml_file(monkeypatch, [command])

    with pytest.raises(ValueError, match="action"):
        load_commands()


def test_missing_entity_is_rejected(monkeypatch):
    command = valid_command()
    del command["entity"]

    create_yaml_file(monkeypatch, [command])

    with pytest.raises(ValueError, match="entity"):
        load_commands()


def test_invalid_example_type_is_rejected(monkeypatch):
    commands = [
        valid_command(
            examples=["Show vendors", 123]
        )
    ]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="invalid example"):
        load_commands()


def test_empty_commands_list_is_rejected(monkeypatch):
    create_yaml_file(monkeypatch, [])

    with pytest.raises(ValueError, match="non-empty"):
        load_commands()
