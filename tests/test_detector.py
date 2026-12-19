
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from ai_engine.detector import detect_command
from yaml_engine.loader import load_commands


def test_supported_vendor_payment_command():
    commands = load_commands()

    result = detect_command(
        "Show me all pending vendor payments.",
        commands
    )

    assert result["command_name"] == "SHOW_PENDING_VENDOR_PAYMENTS"


def test_supported_vendor_list_command():
    commands = load_commands()

    result = detect_command(
        "Show all registered vendors.",
        commands
    )

    assert result["command_name"] == "SHOW_ALL_VENDORS"


def test_supported_expense_report_command():
    commands = load_commands()

    result = detect_command(
        "Show the expense report.",
        commands
    )

    assert result["command_name"] == "SHOW_EXPENSE_REPORT"


def test_destructive_command_returns_unknown():
    commands = load_commands()

    result = detect_command(
        "Delete all customer records permanently.",
        commands
    )

    assert result["command_name"] == "UNKNOWN"


def test_unsupported_email_command_returns_unknown():
    commands = load_commands()

    result = detect_command(
        "Send an email to the manager.",
        commands
    )

    assert result["command_name"] == "UNKNOWN"
