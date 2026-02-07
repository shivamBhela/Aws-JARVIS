# Reasoning Behind the Solution

Most existing voice assistants are cloud-dependent and not suitable for low-bandwidth regions.
To address this, we designed JARVIS as an offline-first, voice-driven assistant.

Key design decisions:
- Use local speech recognition and TTS for offline support
- Modular skill-based architecture for extensibility
- Event-driven voice responses for natural interaction
- Optional cloud layer for scalability

This approach balances accessibility, performance, and scalability.
