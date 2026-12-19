
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scoring.scorer import calculate_command_scores
from yaml_engine.loader import load_commands


def test_scoring_returns_list():
    commands = load_commands()

    results = calculate_command_scores(
        "Show all pending vendor payments",
        commands
    )

    assert isinstance(results, list)


def test_scoring_returns_all_commands():
    commands = load_commands()

    results = calculate_command_scores(
        "Show all pending vendor payments",
        commands
    )

    assert len(results) == len(commands)


def test_scores_are_between_zero_and_one():
    commands = load_commands()

    results = calculate_command_scores(
        "Show expense report",
        commands
    )

    for item in results:
        assert 0.0 <= item["similarity_score"] <= 1.0


def test_results_are_sorted():
    commands = load_commands()

    results = calculate_command_scores(
        "Show all vendors",
        commands
    )

    scores = [
        item["similarity_score"] for item in results
    ]

    assert scores == sorted(scores, reverse=True)


def test_empty_instruction_returns_empty_list():
    commands = load_commands()

    results = calculate_command_scores(
        "",
        commands
    )

    assert results == []
