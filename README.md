# Local AI-Based Intelligent Command Detection System

## 1. Project Overview

The Local AI-Based Intelligent Command Detection System is a Python-based application that uses a locally running AI model to understand natural-language instructions and identify the most suitable command from predefined YAML command definitions.

The system supports English, Hindi, Marathi, and other languages through a local AI model.

It detects the user's intent, identifies the matching command, provides an explanation, and displays a confidence score.

**Important:** This system only suggests commands. It does not execute commands or modify the actual project.

## 2. Key Features

- AI-based natural-language command detection.
- Multilingual instruction understanding.
- YAML-based command configuration.
- Local AI processing using Ollama.
- Qwen 2.5 3B Instruct model integration.
- TF-IDF and cosine similarity-based command scoring.
- Top 3 similar command suggestions.
- Confidence threshold validation.
- Unsupported command detection.
- Detection history logging.
- Detection history viewer.
- Accuracy evaluation using a test dataset.
- Safe command suggestion without automatic execution.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Ollama | Local AI model execution |
| Qwen 2.5 3B Instruct | Natural-language understanding |
| YAML | Command configuration |
| Scikit-learn | TF-IDF and cosine similarity |
| PyYAML | YAML file processing |
| JSON | AI response and detection history |
| Pytest | Testing support |

## 4. Project Structure

```text
local-ai-command-detector/
│
├── ai_engine/
│   └── detector.py
│
├── yaml_engine/
│   └── loader.py
│
├── scoring/
│   └── scorer.py
│
├── logs/
│   ├── logger.py
│   ├── history_viewer.py
│   └── detection_history.jsonl
│
├── tests/
│   └── evaluate_accuracy.py
│
├── config/
│   └── commands.yaml
│
├── data/
│   └── test_dataset.yaml
│
├── app/
├── command_detector/
├── terminal/
├── docs/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

## 5. System Requirements

- Windows operating system.
- Python 3.13.
- Ollama installed.
- Qwen 2.5 3B Instruct model.
- Minimum available memory suitable for running the selected local model.

## 6. Installation and Setup

### Step 1: Clone or Download the Project

Open the project directory in Visual Studio Code.

### Step 2: Create a Virtual Environment

```powershell
py -3.13 -m venv venv
```

### Step 3: Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Python Dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Install and Start Ollama

Install Ollama and ensure its service is running.

### Step 6: Download the AI Model

```powershell
ollama pull qwen2.5:3b-instruct
```

## 7. Running the Application

Run the following command from the project root directory:

```powershell
python main.py
```

Enter a natural-language instruction when prompted.

## 8. Example

**User Input:**

```text
Show me all pending vendor payments.
```

**Expected Output:**

```text
COMMAND DETECTION RESULT
---------------------------------------------
Command Name : SHOW_PENDING_VENDOR_PAYMENTS
Actual Command : vendor payments --status pending
Explanation : User intent matches the command for showing pending vendor payments.
Confidence : 1.00

Detection history saved successfully.

Note: This command is only a suggestion.
It has NOT been executed.
```

## 9. YAML Command Configuration

Commands are maintained in:

```text
config/commands.yaml
```

Each command contains:

- `name`: Unique command identifier.
- `description`: Description of the command.
- `command`: Actual command suggestion.
- `examples`: Example natural-language instructions.

Currently supported commands:

1. SHOW_PENDING_VENDOR_PAYMENTS
2. SHOW_ALL_VENDORS
3. SHOW_EXPENSE_REPORT

New commands can be added by updating the YAML configuration.

## 10. Detection History

The system stores detection records in:

```text
logs/detection_history.jsonl
```

The history viewer can be started using:

```powershell
python .\logs\history_viewer.py
```

Available options:

1. View All Detection History
2. View Successful Detections
3. View Unknown Commands
4. View Low Confidence Detections
5. View Detection Summary
6. Exit

## 11. Accuracy Evaluation

Run the evaluation script:

```powershell
python .\tests\evaluate_accuracy.py
```

The evaluation compares predicted command names with expected command labels in the test dataset.

**Latest Evaluation Result:**

| Metric | Result |
|---|---:|
| Total Test Cases | 15 |
| Correct Predictions | 15 |
| Incorrect Predictions | 0 |
| Errors | 0 |
| Accuracy | 100% |

Note: This result applies only to the current 15 test cases. It does not guarantee 100% accuracy for all possible user instructions.

## 12. Confidence Threshold

The application currently uses:

```python
CONFIDENCE_THRESHOLD = 0.70
```

If the AI-generated confidence score is below the configured threshold, the system reports a low-confidence detection instead of displaying the command as a successful match.

## 13. Safety and Limitations

- The system does not automatically execute commands.
- Only predefined YAML commands can be suggested.
- Unsupported instructions are classified as UNKNOWN.
- Destructive actions are rejected by the current safety checks.
- AI-generated confidence scores are not a substitute for measured accuracy.
- Detection quality depends on command definitions, input language, and model performance.

## 14. Future Enhancements

- Web-based user interface.
- Improved multilingual intent detection.
- Expanded command definitions.
- Larger evaluation datasets.
- Improved action and entity validation.
- Advanced detection analytics.
- Enhanced command security and validation.

## 15. Conclusion

The Local AI-Based Intelligent Command Detection System provides an intelligent approach to understanding natural-language instructions and mapping them to predefined commands.

By combining local AI processing, YAML configuration, similarity scoring, confidence validation, and detection history, the application provides a flexible and controlled command suggestion system.