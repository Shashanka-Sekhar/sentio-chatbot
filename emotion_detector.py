def detect_emotion(text):
    text = text.lower()

    sad_keywords = ["sad", "down", "depressed", "cry", "hurt", "miserable", "heartbroken", "gloomy", "hopeless", "blue", "dejected", "sorrowful", "gutted", "bummed", "down bad", "in my feels"]
    anxious_keywords = ["anxious", "panic", "scared", "worried", "apprehensive", "nervous", "uneasy", "on edge", "jittery", "dread", "spiraling", "shook", "tweaking", "pressed", "restless"]
    lonely_keywords = ["lonely", "alone", "no one", "ignored", "isolated", "abandoned", "excluded", "forsaken", "ghosted", "left on read", "lonesome", "unloved", "alienated", "invisible"]
    stressed_keywords = ["stressed", "overwhelmed", "pressure", "tired", "exhausted", "frazzled", "burnt out", "drained", "strained", "cooked", "frantic", "burdened", "overloaded", "snapping"]

    if any(word in text for word in sad_keywords):
        return "sad"
    if any(word in text for word in anxious_keywords):
        return "anxious"
    if any(word in text for word in lonely_keywords):
        return "lonely"
    if any(word in text for word in stressed_keywords):
        return "stressed"

    return "neutral"
