
import sys
from pathlib import Path

import yaml


# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


from yaml_engine.loader import load_commands
from ai_engine.detector import detect_command


# Test dataset location
DATASET_PATH = PROJECT_ROOT / "data" / "test_dataset.yaml"


def load_test_dataset():
    """Load test cases from YAML dataset."""

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Test dataset not found: {DATASET_PATH}"
        )

    with DATASET_PATH.open(
        "r",
        encoding="utf-8-sig"
    ) as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise ValueError("Invalid test dataset format.")

    test_cases = data.get("test_cases")

    if not isinstance(test_cases, list) or not test_cases:
        raise ValueError("No test cases found in dataset.")

    required_fields = ("input", "expected_command")

    for index, test_case in enumerate(test_cases, start=1):
        if not isinstance(test_case, dict):
            raise ValueError(
                f"Test case #{index} must be a YAML mapping."
            )

        missing = [
            field for field in required_fields
            if field not in test_case
        ]

        if missing:
            raise ValueError(
                f"Test case #{index} missing fields: "
                f"{', '.join(missing)}"
            )

    return test_cases


def evaluate_accuracy():
    """Evaluate AI command detection accuracy."""

    print("\nAI COMMAND DETECTION - ACCURACY EVALUATION")
    print("=" * 55)

    try:
        available_commands = load_commands()
        test_cases = load_test_dataset()

    except Exception as error:
        print(f"\nLoading Error: {error}")
        return

    total_tests = len(test_cases)
    correct_predictions = 0
    incorrect_predictions = 0
    error_count = 0

    for index, test_case in enumerate(test_cases, start=1):

        user_input = test_case["input"]
        expected_command = test_case["expected_command"]

        print(f"\nTest Case : {index}")
        print(f"Input     : {user_input}")
        print(f"Expected  : {expected_command}")

        try:
            result = detect_command(
                user_input,
                available_commands
            )

            if not isinstance(result, dict):
                raise ValueError("Invalid AI response.")

            predicted_command = result.get(
                "command_name",
                "UNKNOWN"
            )

            if not isinstance(predicted_command, str):
                predicted_command = "UNKNOWN"

            print(f"Predicted : {predicted_command}")

            if predicted_command == expected_command:
                correct_predictions += 1
                print("Status    : PASS")

            else:
                incorrect_predictions += 1
                print("Status    : FAIL")

        except Exception as error:
            error_count += 1
            incorrect_predictions += 1

            print(f"Error     : {error}")
            print("Status    : ERROR")

    # Calculate actual accuracy
    accuracy = (
        correct_predictions / total_tests
    ) * 100

    print("\n" + "=" * 55)
    print("FINAL EVALUATION REPORT")
    print("-" * 55)

    print(f"Total Test Cases      : {total_tests}")
    print(f"Correct Predictions   : {correct_predictions}")
    print(f"Incorrect Predictions : {incorrect_predictions}")
    print(f"Errors                : {error_count}")
    print(f"Accuracy              : {accuracy:.2f}%")

    print("=" * 55)

    print("\nNote: Accuracy is calculated using")
    print("the expected command labels in the test dataset.")


if __name__ == "__main__":
    evaluate_accuracy()
