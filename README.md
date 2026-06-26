# Terminal Co-Pilot with LM Studio

A simple Python-based terminal assistant that connects to your local Gemma model running in LM Studio.

## Prerequisites

1. **Python**: You must have Python installed. You can download it from [python.org](https://www.python.org/downloads/) or the Microsoft Store. Make sure to check the box "Add Python to PATH" during installation.
2. **LM Studio**: You must have LM Studio installed and the **Local Server** running on port 1234.

## Setup

1. Open your terminal in this folder.
2. Install the required `openai` Python library:
   ```cmd
   pip install -r requirements.txt
   ```

## Usage

You can use the provided `copilot.bat` script.

**Interactive Mode:**
Simply run the script with no arguments to start chatting with your local model:
```cmd
copilot
```

**One-Shot Mode:**
Ask a question directly from the command line:
```cmd
copilot how to undo a git commit
```

**Adding to Path:**
For convenience, you can add this directory (`c:\Users\UmeshPagar\Desktop\Workshop_Gemma`) to your system's Environment Variables `PATH`. Then you can run the `copilot` command from anywhere!
