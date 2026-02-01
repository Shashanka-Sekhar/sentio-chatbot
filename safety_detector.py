def detect_crisis(text):
    text = text.lower()

    crisis_keywords = [
        "kill myself",
        "end my life",
        "suicide",
        "self harm",
        "cut myself",
        "no reason to live",
        "want to die",
        "better off dead",
        "jump off",
        "hang myself",
        "end all"
    ]

    for phrase in crisis_keywords:
        if phrase in text:
            return True

    return False
