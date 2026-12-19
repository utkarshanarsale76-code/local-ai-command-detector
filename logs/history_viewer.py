
import json
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parent / "detection_history.jsonl"


def load_history():
    """Load detection history from JSONL file."""

    if not LOG_FILE.exists():
        print("\nNo detection history found.")
        return []

    history = []

    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                history.append(json.loads(line))
            except json.JSONDecodeError:
                print(
                    f"\nWarning: Invalid log entry at line {line_number}."
                )

    return history


def display_history(records):
    """Display detection history records."""

    if not records:
        print("\nNo records available.")
        return

    print("\nDETECTION HISTORY")
    print("=" * 75)

    for index, record in enumerate(records, start=1):
        print(f"\nRecord       : {index}")
        print(f"Timestamp    : {record.get('timestamp', 'N/A')}")
        print(f"User Input   : {record.get('user_input', 'N/A')}")
        print(f"Command      : {record.get('detected_command', 'N/A')}")
        print(f"Confidence   : {record.get('confidence', 'N/A')}")
        print(f"Similarity   : {record.get('similarity_score', 'N/A')}")
        print(f"Status       : {record.get('status', 'N/A')}")
        print("-" * 75)


def display_summary(history):
    """Display detection history statistics."""

    total = len(history)

    successful = sum(
        1 for record in history
        if record.get("status") == "SUCCESS"
    )

    unknown = sum(
        1 for record in history
        if record.get("status") == "UNKNOWN"
    )

    low_confidence = sum(
        1 for record in history
        if record.get("status") == "LOW_CONFIDENCE"
    )

    print("\nDETECTION HISTORY SUMMARY")
    print("=" * 40)
    print(f"Total Detections : {total}")
    print(f"Successful       : {successful}")
    print(f"Unknown          : {unknown}")
    print(f"Low Confidence   : {low_confidence}")
    print("=" * 40)


def main():
    history = load_history()

    print("\nLOCAL AI COMMAND DETECTION SYSTEM")
    print("DETECTION HISTORY VIEWER")
    print("=" * 40)

    while True:
        print("\n1. View All Detection History")
        print("2. View Successful Detections")
        print("3. View Unknown Commands")
        print("4. View Low Confidence Detections")
        print("5. View Detection Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_history(history)

        elif choice == "2":
            records = [
                item for item in history
                if item.get("status") == "SUCCESS"
            ]
            display_history(records)

        elif choice == "3":
            records = [
                item for item in history
                if item.get("status") == "UNKNOWN"
            ]
            display_history(records)

        elif choice == "4":
            records = [
                item for item in history
                if item.get("status") == "LOW_CONFIDENCE"
            ]
            display_history(records)

        elif choice == "5":
            display_summary(history)

        elif choice == "6":
            print("\nExiting History Viewer.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
