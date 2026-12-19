
import json
from pathlib import Path
from datetime import datetime


# Project log directory
LOG_DIR = Path(__file__).resolve().parent

# Detection history file
LOG_FILE = LOG_DIR / "detection_history.jsonl"


def log_detection(
    user_input,
    command_name,
    confidence,
    similarity_score,
    status
):
    """
    Save command detection details to a JSONL log file.
    """

    try:
        LOG_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        log_entry = {
            "timestamp": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            "user_input": user_input,
            "detected_command": command_name,
            "confidence": round(float(confidence), 4),
            "similarity_score": round(
                float(similarity_score), 4
            ),
            "status": status
        }

        with LOG_FILE.open(
            "a",
            encoding="utf-8"
        ) as file:
            file.write(
                json.dumps(
                    log_entry,
                    ensure_ascii=False
                ) + "\n"
            )

        return True

    except (OSError, TypeError, ValueError) as error:
        print(f"\nLogging Error: {error}")
        return False


if __name__ == "__main__":
    success = log_detection(
        user_input="Show me all pending vendor payments.",
        command_name="SHOW_PENDING_VENDOR_PAYMENTS",
        confidence=1.0,
        similarity_score=0.6012,
        status="SUCCESS"
    )

    if success:
        print("Detection log saved successfully.")
        print(f"Log File: {LOG_FILE}")
