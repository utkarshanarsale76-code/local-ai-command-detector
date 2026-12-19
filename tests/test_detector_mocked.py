
import sys
import json
from pathlib import Path

import pytest

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from ai_engine.detector import detect_command
from yaml_engine.loader import load_commands


@pytest.fixture
def commands():
    """Load available YAML commands."""
    return load_commands()


def mock_ollama_response(monkeypatch, content):
    """Mock Ollama with a predefined JSON response."""

    def fake_chat(**kwargs):
        return {
            "message": {
                "content": json.dumps(content, ensure_ascii=False)
            }
        }

    monkeypatch.setattr(
        "ai_engine.detector.ollama.chat",
        fake_chat
    )


def test_valid_ai_response(monkeypatch, commands):
    mock_ollama_response(
        monkeypatch,
        {
            "command_name": "SHOW_ALL_VENDORS",
            "reason": "The user wants to see all vendors.",
            "confidence": 0.95
        }
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "SHOW_ALL_VENDORS"
    assert result["reason"] == "The user wants to see all vendors."
    assert result["confidence"] == 0.95


def test_invalid_json_response(monkeypatch, commands):
    def fake_chat(**kwargs):
        return {
            "message": {
                "content": "This is not valid JSON"
            }
        }

    monkeypatch.setattr(
        "ai_engine.detector.ollama.chat",
        fake_chat
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0


def test_ollama_connection_error(monkeypatch, commands):
    def fake_chat(**kwargs):
        raise ConnectionError("Ollama is unavailable")

    monkeypatch.setattr(
        "ai_engine.detector.ollama.chat",
        fake_chat
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0


def test_unsupported_command_name(monkeypatch, commands):
    mock_ollama_response(
        monkeypatch,
        {
            "command_name": "DELETE_ALL_RECORDS",
            "reason": "Delete records.",
            "confidence": 0.99
        }
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "UNKNOWN"


@pytest.mark.parametrize(
    "confidence",
    [
        -0.1,
        1.1,
        "invalid",
        None,
        float("nan"),
        float("inf")
    ]
)
def test_invalid_confidence_returns_unknown(
    monkeypatch,
    commands,
    confidence
):
    mock_ollama_response(
        monkeypatch,
        {
            "command_name": "SHOW_ALL_VENDORS",
            "reason": "Show vendors.",
            "confidence": confidence
        }
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0


def test_missing_command_name_returns_unknown(monkeypatch, commands):
    mock_ollama_response(
        monkeypatch,
        {
            "reason": "Show vendors.",
            "confidence": 0.95
        }
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "UNKNOWN"


def test_missing_reason_uses_default_message(monkeypatch, commands):
    mock_ollama_response(
        monkeypatch,
        {
            "command_name": "SHOW_ALL_VENDORS",
            "confidence": 0.95
        }
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "SHOW_ALL_VENDORS"
    assert result["reason"] == "No explanation provided."


def test_ai_unknown_response(monkeypatch, commands):
    mock_ollama_response(
        monkeypatch,
        {
            "command_name": "UNKNOWN",
            "reason": "No suitable command found.",
            "confidence": 0.0
        }
    )

    result = detect_command("Show all vendors", commands)

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0


# Action and entity validation tests

def test_missing_action_returns_unknown(monkeypatch, commands):
    invalid_commands = [item.copy() for item in commands]
    del invalid_commands[0]["action"]

    result = detect_command(
        "Show all vendors",
        invalid_commands
    )

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0


def test_missing_entity_returns_unknown(monkeypatch, commands):
    invalid_commands = [item.copy() for item in commands]
    del invalid_commands[0]["entity"]

    result = detect_command(
        "Show all vendors",
        invalid_commands
    )

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0


@pytest.mark.parametrize(
    "field",
    ["action", "entity"]
)
def test_empty_metadata_returns_unknown(
    commands,
    field
):
    invalid_commands = [item.copy() for item in commands]
    invalid_commands[0][field] = "   "

    result = detect_command(
        "Show all vendors",
        invalid_commands
    )

    assert result["command_name"] == "UNKNOWN"
    assert result["confidence"] == 0.0
