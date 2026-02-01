import requests
from safety_detector import detect_crisis
from crisis_response import crisis_message
from personality import SYSTEM_PROMPT
from emotion_detector import detect_emotion
from response_style import emotion_instruction
from memory_manager import load_memory, update_name, add_mood
from name_detector import detect_name

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def get_response(user_message, chat_history):

    if detect_crisis(user_message):
        return crisis_message()

    memory = load_memory()

    name = detect_name(user_message)
    if name and memory["name"] is None:
        update_name(name)
        return f"It’s really nice to meet you, {name} 😊"

    emotion = detect_emotion(user_message)
    add_mood(emotion)

    style = emotion_instruction(emotion)

    name_text = (
        f"The user's name is {memory['name']}."
        if memory["name"] else ""
    )

    mood_text = (
        f"Recent emotions: {', '.join(memory['mood_history'])}."
        if memory["mood_history"] else ""
    )

    prompt = f"""
{SYSTEM_PROMPT}

{name_text}
{mood_text}

User emotion: {emotion}
Response style: {style}

Conversation:
"""

    for msg in chat_history:
        role = "User" if msg["role"] == "user" else "Assistant"
        prompt += f"{role}: {msg['content']}\n"

    prompt += f"User: {user_message}\nAssistant:"

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]

