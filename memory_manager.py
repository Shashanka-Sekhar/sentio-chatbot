import json

MEMORY_FILE = "memory.json"

def load_memory():
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def update_name(name):
    memory = load_memory()
    memory["name"] = name
    save_memory(memory)

def add_mood(emotion):
    memory = load_memory()
    memory["mood_history"].append(emotion)
    memory["mood_history"] = memory["mood_history"][-5:]
    save_memory(memory)
