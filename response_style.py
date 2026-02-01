def emotion_instruction(emotion):
    if emotion == "sad":
        return "Respond with empathy. Validate feelings. Avoid advice unless asked."
    if emotion == "lonely":
        return "Be emotionally present. Reassure user they are not alone."
    if emotion == "anxious":
        return "Calm tone. Help user slow down and breathe."
    if emotion == "stressed":
        return "Acknowledge pressure. Offer small, realistic suggestions."
    return "Respond like a supportive friend."
