# Architecture Design

The system follows a layered architecture:

1. Voice Layer
   - Wake word detection
   - Speech-to-text
   - Text-to-speech

2. Intent Layer
   - Command parsing
   - Intent classification

3. Skill Layer
   - Calculator
   - System automation
   - Search
   - Entertainment

4. System Layer
   - OS interaction
   - Browser automation

5. Cloud Layer (Optional)
   - AWS EC2 for heavy AI
   - AWS Lambda for APIs
   - AWS S3 for logs/models

Offline tasks are handled locally, while cloud is used only when required.
