def detect_name(text):
    text = text.lower()

    if "my name is" in text:
        return text.split("my name is")[-1].strip().title()

    return None
