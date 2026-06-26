# Terminal Co-Pilot with LM Studio

A simple Python-based terminal assistant that connects to your local Gemma model running in LM Studio. It can suggest terminal commands and automatically execute them for you!

## Prerequisites

1. **Python**: You must have Python 3 installed. You can download it from [python.org](https://www.python.org/downloads/) or the Microsoft Store. Make sure to check the box "Add Python to PATH" during installation.
2. **LM Studio**: You must have LM Studio installed.
3. **Running the Server & Loading the Model**: 
   - You need to start the Local Server on port `1234`. (You can do this by running `lms server start` in your terminal, or clicking the Server button in the LM Studio app).
   - You **must** load a model (like Gemma) into memory. (You can do this by running `lms load` in your terminal and selecting your model, or loading it via the LM Studio UI).

## Setup

1. Open your terminal in this folder.
2. Install the required `openai` Python library:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

You can use the provided `copilot.bat` script. Note: If you are using PowerShell and haven't added this directory to your PATH, you must prefix the command with `.\` (e.g., `.\copilot`).

### Interactive Mode
Simply run the script with no arguments to start chatting with your local model:
```powershell
.\copilot
```
*(You can type 'exit' or 'quit' to leave the chat).*

### One-Shot Mode
Ask a question directly from the command line:
```powershell
.\copilot "how to list files in a directory"
```

### Automatic Command Execution
When the AI suggests a command, the script will automatically pause and prompt you:
`Do you want to execute this command? (y/n/e to edit): `
- `y`: Securely runs the command in PowerShell and prints the output.
- `n`: Skips execution.
- `e`: Allows you to edit the command before running it.

If you are using **Interactive Mode**, the output of the executed command is fed back to the AI so it knows what happened!

## Adding to Path (Optional but Recommended)
For convenience, you can add this directory (`c:\Users\UmeshPagar\Desktop\Workshop_Gemma`) to your Windows system's Environment Variables `PATH`. Then you can run the `copilot` command from any folder on your computer!
