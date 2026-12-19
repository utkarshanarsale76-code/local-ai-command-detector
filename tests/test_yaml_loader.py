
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


# Helper function to create temporary YAML files
def create_yaml_file(monkeypatch, commands):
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


# Existing tests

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


# New validation tests

def test_duplicate_command_names_are_rejected(monkeypatch):
    commands = [
        {
            "name": "SHOW_VENDORS",
            "description": "Show vendors",
            "command": "vendor list",
            "examples": ["Show vendors"]
        },
        {
            "name": "SHOW_VENDORS",
            "description": "Display vendors",
            "command": "vendor show",
            "examples": ["Display vendors"]
        }
    ]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="Duplicate command name"):
        load_commands()


def test_empty_command_name_is_rejected(monkeypatch):
    commands = [{
        "name": "",
        "description": "Show vendors",
        "command": "vendor list",
        "examples": ["Show vendors"]
    }]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="non-empty string"):
        load_commands()


def test_invalid_example_type_is_rejected(monkeypatch):
    commands = [{
        "name": "SHOW_VENDORS",
        "description": "Show vendors",
        "command": "vendor list",
        "examples": ["Show vendors", 123]
    }]

    create_yaml_file(monkeypatch, commands)

    with pytest.raises(ValueError, match="invalid example"):
        load_commands()


def test_empty_commands_list_is_rejected(monkeypatch):
    create_yaml_file(monkeypatch, [])

    with pytest.raises(ValueError, match="non-empty"):
        load_commands()
