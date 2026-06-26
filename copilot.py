import os
import sys
import re
import subprocess
from openai import OpenAI

# Initialize the OpenAI client pointing to the local LM Studio server
# The default port for LM Studio is 1234
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

# System prompt to define the assistant's behavior
SYSTEM_PROMPT = """You are a helpful terminal co-pilot. 
The user is working in a Windows PowerShell environment.
Provide clear, concise commands. 
If the user asks for a command, prioritize providing the command block first, followed by a very brief explanation.
In the future, you will also act as a Kubernetes (K8s) SRE agent, so be prepared to assist with kubectl commands.
"""

def extract_command(text):
    """Extracts the first markdown code block from the response."""
    # Match ```<optional_lang>\n<command>\n```
    match = re.search(r'```(?:bash|powershell|cmd)?\n(.*?)\n```', text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return None

def execute_command_with_prompt(command):
    """Prompts the user for approval and executes the command."""
    print(f"\n[Copilot suggests running:]\n> {command}")
    
    while True:
        choice = input("Do you want to execute this command? (y/n/e to edit): ").strip().lower()
        if choice == 'y':
            break
        elif choice == 'n':
            print("Execution skipped.")
            return None
        elif choice == 'e':
            command = input("Edit command: ").strip()
            if not command:
                print("Execution skipped.")
                return None
            break
        else:
            print("Please enter 'y', 'n', or 'e'.")
            
    print("-" * 50)
    print("Executing...\n")
    try:
        # Run using powershell instead of default cmd
        result = subprocess.run(["powershell", "-Command", command], capture_output=True, text=True)
        
        output = result.stdout
        if result.stderr:
            output += "\n[STDERR]\n" + result.stderr
            
        print(output)
        print("-" * 50)
        return output
    except Exception as e:
        error_msg = f"Failed to execute command: {e}"
        print(error_msg)
        return error_msg

def chat_interactive():
    print("Terminal Co-Pilot initialized. Type 'exit' or 'quit' to close.")
    print("Connected to Local LM Studio (Gemma model).")
    print("-" * 50)
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    
    while True:
        try:
            user_input = input("\n> ")
            if user_input.lower() in ['exit', 'quit']:
                break
            if not user_input.strip():
                continue
                
            messages.append({"role": "user", "content": user_input})
            
            response = client.chat.completions.create(
                model="local-model",
                messages=messages,
                temperature=0.7,
                stream=True,
            )
            
            print("\nCopilot: ", end="", flush=True)
            full_response = ""
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    full_response += content
            print("\n")
            
            messages.append({"role": "assistant", "content": full_response})
            
            # Extract and execute command if present
            command = extract_command(full_response)
            if command:
                output = execute_command_with_prompt(command)
                if output is not None:
                    # Feed the output back into the chat context
                    messages.append({
                        "role": "user", 
                        "content": f"The command was executed. Output:\n{output}\n(No need to respond unless there's an error to fix or I ask a follow-up question.)"
                    })
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"\nError connecting to LM Studio: {e}")
            print("Please ensure LM Studio Local Server is running on port 1234.")
            break

def one_shot_query(query):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": query}
    ]
    
    try:
        response = client.chat.completions.create(
            model="local-model",
            messages=messages,
            temperature=0.7,
            stream=True,
        )
        
        full_response = ""
        for chunk in response:
            if chunk.choices[0].delta.content is not None:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                full_response += content
        print()
        
        # Extract and execute command if present
        command = extract_command(full_response)
        if command:
            execute_command_with_prompt(command)
            
    except Exception as e:
        print(f"Error connecting to LM Studio: {e}")
        print("Please ensure LM Studio Local Server is running on port 1234.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_query = " ".join(sys.argv[1:])
        one_shot_query(user_query)
    else:
        chat_interactive()
