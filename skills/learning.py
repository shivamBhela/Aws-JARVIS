def learn_topic(command):
    topic = command.replace("learn", "").strip()
    if not topic:
        return "Tell me what you want to learn."
    return f"I am learning about {topic}. This module can be connected to AI models."
