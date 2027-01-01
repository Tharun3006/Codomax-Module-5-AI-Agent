from google import genai
from google.genai import types

# Connect Gemini API
# API key is loaded securely from environment variable
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# Calculator tool
def calculator(a: float, b: float, operation: str) -> str:
    """Perform basic calculations."""
    if operation == "add":
        return str(a + b)
    elif operation == "subtract":
        return str(a - b)
    elif operation == "multiply":
        return str(a * b)
    elif operation == "divide":
        return str(a / b) if b != 0 else "Cannot divide by zero"
    return "Invalid operation"

# Memory tool
agent_memory = {}

def save_memory(key: str, value: str) -> str:
    """Save information."""
    agent_memory[key] = value
    return f"Saved {key} successfully"

def read_memory(key: str) -> str:
    """Retrieve information."""
    return agent_memory.get(key, "Information not found")

# Configure tools
config = types.GenerateContentConfig(
    tools=[calculator, save_memory, read_memory],
    temperature=0.2
)

# Run AI Agent
def run_agent(message):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message,
        config=config
    )
    print("AI Agent Response:")
    print(response.text)

# Test
if __name__ == "__main__":
    run_agent("Use the calculator tool to calculate 25 + 15.")
