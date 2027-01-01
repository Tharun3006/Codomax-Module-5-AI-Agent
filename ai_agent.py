# Codomax Internship - Module 05
# AI Agents, Tools and Automation

memory = {}

# Program 1: Function Calling
def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b


# Program 2: Tool Calling
def calculator_tool(a, b):
    return add_numbers(a, b)


# Program 3: Agent Memory
def save_memory(key, value):
    memory[key] = value

def retrieve_memory(key):
    return memory.get(key, "Information not found")


# Program 4: Simple AI Agent
def ai_agent(user_input):

    if user_input == "add":
        return f"Addition Result: {calculator_tool(10, 20)}"

    elif user_input == "remember":
        save_memory("name", "Tharun")
        return "Your name has been saved."

    elif user_input == "recall":
        return "Your name is " + retrieve_memory("name")

    else:
        return "Sorry, I don't understand."


# Testing the AI Agent
print(ai_agent("add"))
print(ai_agent("remember"))
print(ai_agent("recall"))
