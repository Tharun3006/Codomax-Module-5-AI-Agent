# Program 3: Agent Memory and State Management

memory = {}

def save_memory(key, value):
    memory[key] = value

def retrieve_memory(key):
    return memory.get(key, "Information not found")

# Store information
save_memory("name", "Tharun")
save_memory("course", "Generative AI")

# Retrieve information
print("AI Agent Memory")
print("Name:", retrieve_memory("name"))
print("Course:", retrieve_memory("course"))
