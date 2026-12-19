import json
import ollama


MODEL_NAME = "qwen2.5:3b-instruct"


# Unsupported destructive actions
DESTRUCTIVE_WORDS = [
    # English
    "delete", "remove", "erase", "destroy",

    # Hindi
    "हटाओ", "हटाना", "मिटाओ", "मिटाना", "डिलीट",

    # Marathi
    "हटव", "काढून टाक", "पुसून टाक", "मिटव"
]


# Entities not supported by the current YAML commands
UNSUPPORTED_ENTITIES = [
    # English
    "customer", "customers", "client", "clients",

    # Hindi
    "ग्राहक", "ग्राहकों",

    # Marathi
    "ग्राहकांची", "ग्राहकांचा", "ग्राहकांना"
]


def detect_command(user_instruction, available_commands):

    instruction = user_instruction.strip().lower()

    # Step 1: Reject unsupported destructive actions
    if any(word in instruction for word in DESTRUCTIVE_WORDS):

        return {
            "command_name": "UNKNOWN",
            "reason": "The requested destructive action is not supported.",
            "confidence": 0.0
        }

    # Step 2: Reject unsupported entities
    if any(word in instruction for word in UNSUPPORTED_ENTITIES):

        return {
            "command_name": "UNKNOWN",
            "reason": "The requested entity is not supported by available commands.",
            "confidence": 0.0
        }

    # Step 3: AI-based command detection
    prompt = f"""
You are a strict multilingual command detection system.

Your task is to match the user's actual intent
with the available YAML command definitions.

RULES:

1. Select only a command from the provided YAML list.
2. Never invent a command.
3. Understand the user's actual intent.
4. Support English, Hindi, Marathi and other languages.
5. Match the requested action with the command action.
6. Match the requested entity with the command entity.
7. Never confuse customers with vendors.
8. Never match DELETE with SHOW or DISPLAY.
9. Never match different primary actions.
10. If no suitable command exists, return UNKNOWN.
11. If uncertain, return UNKNOWN.
12. Never execute any command.

Available commands:

{json.dumps(available_commands, indent=2)}

User instruction:

{user_instruction}

Return JSON only:

{{
    "command_name": "COMMAND_NAME or UNKNOWN",
    "reason": "Short explanation",
    "confidence": 0.0
}}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )

    result = json.loads(response["message"]["content"])

    return result