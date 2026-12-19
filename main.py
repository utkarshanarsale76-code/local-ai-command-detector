
import math

from yaml_engine.loader import load_commands
from ai_engine.detector import detect_command
from scoring.scorer import calculate_command_scores
from logs.logger import log_detection


CONFIDENCE_THRESHOLD = 0.70


def save_detection(
    user_input,
    command_name,
    confidence,
    similarity_score,
    status
):
    """Save detection history and report logging status."""

    return log_detection(
        user_input=user_input,
        command_name=command_name,
        confidence=confidence,
        similarity_score=similarity_score,
        status=status
    )


def main():

    print("\nLOCAL AI COMMAND DETECTION SYSTEM")
    print("=" * 45)

    # Step 1: Load YAML commands
    try:
        available_commands = load_commands()

        print(
            f"\nLoaded {len(available_commands)} YAML commands."
        )

    except Exception as error:
        print(f"\nYAML Loading Error: {error}")
        return

    # Step 2: Get user instruction
    try:
        user_instruction = input(
            "\nEnter your instruction: "
        ).strip()

    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        return

    # Step 3: Validate user input
    if not user_instruction or not any(
        char.isalnum() for char in user_instruction
    ):
        print("\nPlease enter a valid instruction.")
        return

    # Step 4: Calculate similarity scores
    try:
        similarity_results = calculate_command_scores(
            user_instruction,
            available_commands
        )

        print("\nTOP 3 SIMILAR COMMANDS")
        print("-" * 45)

        for item in similarity_results[:3]:

            print(
                f"{item['command_name']} : "
                f"{item['similarity_score']:.4f}"
            )

        top_similarity_score = (
            similarity_results[0]["similarity_score"]
            if similarity_results else 0.0
        )

    except Exception as error:
        print(f"\nScoring Error: {error}")
        return

    # Step 5: Detect command using local AI
    try:
        result = detect_command(
            user_instruction,
            available_commands
        )

        if not isinstance(result, dict):
            print("\nInvalid AI response.")
            return

        # Step 6: Validate command name
        command_name = result.get("command_name")

        valid_names = {
            item["name"] for item in available_commands
        }

        if not isinstance(command_name, str):
            command_name = "UNKNOWN"

        if command_name == "UNKNOWN" or command_name not in valid_names:

            saved = save_detection(
                user_input=user_instruction,
                command_name="UNKNOWN",
                confidence=0.0,
                similarity_score=top_similarity_score,
                status="UNKNOWN"
            )

            print("\nNo matching command found.")

            if not saved:
                print("Warning: Detection history could not be saved.")

            return

        # Step 7: Validate explanation
        reason = result.get("reason")

        if not isinstance(reason, str) or not reason.strip():
            reason = "No explanation provided."

        # Step 8: Validate confidence
        try:
            confidence = float(result.get("confidence"))

        except (ValueError, TypeError):
            print("\nInvalid confidence score.")
            return

        if (
            not math.isfinite(confidence)
            or not 0.0 <= confidence <= 1.0
        ):
            print("\nInvalid confidence score.")
            return

        # Step 9: Apply confidence threshold
        if confidence < CONFIDENCE_THRESHOLD:

            saved = save_detection(
                user_input=user_instruction,
                command_name=command_name,
                confidence=confidence,
                similarity_score=top_similarity_score,
                status="LOW_CONFIDENCE"
            )

            print("\nLow confidence detected.")
            print(f"Confidence : {confidence:.2f}")
            print(
                f"Required Confidence : "
                f"{CONFIDENCE_THRESHOLD:.2f}"
            )

            print("Please review the instruction.")

            if not saved:
                print("Warning: Detection history could not be saved.")

            return

        # Step 10: Get matched YAML command
        matched_command = next(
            (
                item for item in available_commands
                if item["name"] == command_name
            ),
            None
        )

        if matched_command is None:
            print("\nMatching command configuration not found.")
            return

        # Step 11: Display detection result
        print("\nCOMMAND DETECTION RESULT")
        print("-" * 45)

        print(
            f"Command Name : {matched_command['name']}"
        )

        print(
            f"Actual Command : {matched_command['command']}"
        )

        print(f"Explanation : {reason}")
        print(f"Confidence : {confidence:.2f}")

        # Step 12: Save detection history
        saved = save_detection(
            user_input=user_instruction,
            command_name=command_name,
            confidence=confidence,
            similarity_score=top_similarity_score,
            status="SUCCESS"
        )

        if saved:
            print("\nDetection history saved successfully.")
        else:
            print("\nWarning: Detection history could not be saved.")

        print("\nNote: This command is only a suggestion.")
        print("It has NOT been executed.")

    except Exception as error:
        print(f"\nAI Detection Error: {error}")


if __name__ == "__main__":
    main()
