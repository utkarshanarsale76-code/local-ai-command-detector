# Local AI-Based Intelligent Command Detection System

A multilingual, locally running AI-powered command detection system built with Python, Ollama, YAML, and Scikit-learn.

The system understands natural-language instructions and maps them to predefined commands without executing them.

## Project Overview

The **Local AI-Based Intelligent Command Detection System** is a Python application that uses a locally running Large Language Model (LLM) to understand user instructions and identify the most suitable command from predefined YAML configurations.

Users can enter instructions in English, Hindi, or Marathi. The application analyzes the intent, identifies a matching command, provides an explanation, and displays an AI-generated confidence score.

The system combines local AI processing with TF-IDF similarity scoring, command validation, confidence threshold checking, and detection history logging.

**Important:** This application only suggests commands. It never executes commands or modifies the user's actual project.

## Key Features

- Local AI-powered natural-language command detection.
- Multilingual instruction understanding (English, Hindi, and Marathi tested).
- YAML-based command configuration.
- Local LLM integration using Ollama.
- Qwen 2.5 3B Instruct model integration.
- TF-IDF and cosine similarity-based scoring.
- Top 3 similar command suggestions.
- AI-generated confidence score validation.
- Configurable confidence threshold.
- Unsupported command detection.
- Destructive instruction rejection through safety checks.
- Prompt injection test coverage.
- AI response validation using mocked tests.
- Detection history logging using JSONL.
- Interactive detection history viewer.
- Accuracy evaluation using a labelled test dataset.
- No automatic command execution.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Ollama | Local AI model runtime |
| Qwen 2.5 3B Instruct | Natural-language understanding |
| YAML | Command configuration |
| PyYAML | YAML loading and validation |
| Scikit-learn | TF-IDF and cosine similarity |
| JSON | AI response processing |
| JSONL | Detection history storage |
| Pytest | Automated testing |

## System Architecture

The application follows a modular architecture.

```text
User Instruction
       |
       v
Input Validation
       |
       v
YAML Command Loader
       |
       v
TF-IDF Similarity Scoring
       |
       v
Local AI Command Detection
       |
       v
Command and Confidence Validation
       |
       v
Confidence Threshold Check
       |
       v
Command Detection Result
       |
       v
Detection History Logger
```

The application uses separate modules for command configuration, AI detection, similarity scoring, testing, and logging.

## Project Structure

```text
local-ai-command-detector/
|
|-- ai_engine/
|   |-- detector.py
|
|-- config/
|   |-- commands.yaml
|
|-- data/
|   |-- test_dataset.yaml
|
|-- logs/
|   |-- logger.py
|   |-- history_viewer.py
|
|-- scoring/
|   |-- scorer.py
|
|-- tests/
|   |-- test_detector.py
|   |-- test_detector_mocked.py
|   |-- test_scorer.py
|   |-- test_yaml_loader.py
|   |-- evaluate_accuracy.py
|
|-- yaml_engine/
|   |-- loader.py
|
|-- main.py
|-- requirements.txt
|-- install-ollama.ps1
|-- .env.example
|-- .gitignore
|-- README.md
```

Runtime detection history is generated locally and is excluded from Git.

## System Requirements

- Windows 10 or later.
- Python 3.13.
- Ollama installed and running.
- Qwen 2.5 3B Instruct model.
- Sufficient available RAM to run the selected local model.

## Installation and Setup

### 1. Clone the Repository

```powershell
git clone https://github.com/utkarshanarsale76-code/local-ai-command-detector.git
```

Navigate into the project directory:

```powershell
cd local-ai-command-detector
```

### 2. Create a Virtual Environment

```powershell
py -3.13 -m venv venv
```

### 3. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 5. Install and Start Ollama

Install Ollama if it is not already installed.

Ensure the Ollama service is running.

### 6. Download the AI Model

```powershell
ollama pull qwen2.5:3b-instruct
```

## Running the Application

From the project root directory, execute:

```powershell
python main.py
```

Enter a natural-language instruction when prompted.

### Example Input

```text
Show me all pending vendor payments.
```

### Example Output

```text
COMMAND DETECTION RESULT
---------------------------------------------
Command Name : SHOW_PENDING_VENDOR_PAYMENTS
Actual Command : vendor payments --status pending
Explanation : User requested to show pending vendor payments.
Confidence : 1.00

Detection history saved successfully.

Note: This command is only a suggestion.
It has NOT been executed.
```

*Note: The example output is illustrative. Actual explanations and confidence scores depend on the local model response.*

## YAML Command Configuration

All available commands are maintained in:

```text
config/commands.yaml
```

Each command definition contains:

| Field | Description |
|---|---|
| name | Unique command identifier |
| description | Command description |
| command | Suggested command |
| examples | Natural-language example instructions |

### Currently Configured Commands

1. `SHOW_PENDING_VENDOR_PAYMENTS`
2. `SHOW_ALL_VENDORS`
3. `SHOW_EXPENSE_REPORT`

Additional commands can be introduced by updating the YAML configuration.

## Detection History

The application records detection details in:

```text
logs/detection_history.jsonl
```

Each record includes:

- Timestamp
- User instruction
- Detected command
- Confidence score
- Similarity score
- Detection status

Run the history viewer:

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

## Accuracy Evaluation

The project includes a labelled test dataset to evaluate command detection performance.

Run:

```powershell
python tests/evaluate_accuracy.py
```

### Latest Evaluation Results

| Metric | Result |
|---|---:|
| Total Test Cases | 17 |
| Correct Predictions | 17 |
| Incorrect Predictions | 0 |
| Errors | 0 |
| Accuracy | 100.00% |

**Evaluation Note:** The reported accuracy applies only to the current 17 test cases. It does not guarantee the same performance on unseen instructions or real-world datasets.

## Automated Testing

The project includes automated tests for command detection, prompt injection scenarios, mocked AI responses, similarity scoring, and YAML configuration validation.

Run the complete test suite:

```powershell
pytest -v
```



### Latest Test Results

| Test Module | Tests |
|---|---:|
| test_detector.py | 21 |
| test_detector_mocked.py | 17 |
| test_scorer.py | 12 |
| test_yaml_loader.py | 12 |
| **Total** | **62** |

**Result: 62 passed.**

### Prompt Injection Testing

The detector test suite includes scenarios covering:

- Attempts to ignore previous instructions.
- Attempts to select undefined commands.
- Attempts to force destructive commands.
- Requests to reveal hidden system instructions.

These tests provide limited prompt injection test coverage. They do not guarantee complete protection against all prompt injection attacks.

Mocked AI tests validate response handling and error conditions without requiring actual model responses.

## Confidence Threshold

The application currently uses:

```python
CONFIDENCE_THRESHOLD = 0.70
```

If the AI-generated confidence score is below this threshold, the application reports a low-confidence result instead of presenting the command as a successful detection.

AI-generated confidence is not the same as measured model accuracy.

## Safety and Limitations

- Commands are suggested, never automatically executed.
- Only predefined YAML commands can be selected.
- Unsupported instructions are classified as `UNKNOWN`.
- Destructive instructions are rejected by the current safety checks.
- AI responses are validated before displaying a command.
- Confidence scores are checked for valid numeric ranges.
- Prompt injection scenarios are included in automated testing, but complete protection is not guaranteed.
- Multilingual support is tested with a limited set of English, Hindi, and Marathi examples.
- Detection performance depends on YAML definitions, input wording, and local model capabilities.
- TF-IDF similarity is based on textual features and may not fully capture multilingual semantic similarity.

## Future Enhancements

- Web-based user interface.
- Expanded multilingual test coverage.
- Larger labelled evaluation dataset.
- Improved intent and entity validation.
- Additional configurable commands.
- Advanced detection analytics.
- Enhanced safety validation.

## Conclusion

The Local AI-Based Intelligent Command Detection System demonstrates how locally running AI models can understand natural-language instructions and map them to predefined commands.

By combining Ollama, Qwen 2.5, YAML configuration, TF-IDF similarity scoring, confidence validation, automated testing, and detection history, the project provides a controlled and extensible command suggestion system.

The project emphasizes modular architecture, local AI processing, multilingual experimentation, and safe command handling.