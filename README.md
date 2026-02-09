🧠 Persona — A Voice-Activated, Personalized AI Agent Framework

Persona is a modular, voice-activated AI agent framework designed to behave like a personal autonomous assistant. It uses a custom wake-up word, natural language understanding, and a plugin-based architecture to perform tasks visibly on the user’s system, giving the feeling that the laptop itself is working autonomously.

The project focuses on adaptability, personalization, and extensibility rather than a single hard-coded use case. New capabilities can be added as plugins without modifying the core agent.

✨ Key Features

🎙️ Custom Wake Word Activation
Uses Porcupine for offline, low-latency wake-word detection (e.g., “Hey Allen”).

🧩 Plugin-Based Architecture
Each capability (MCQ solving, document handling, browser assistance, etc.) is implemented as an independent plugin.

🧠 LLM-Driven Reasoning
Integrates a Large Language Model as a decision-maker and planner, not just a text generator.

👤 Personalized Agent Behavior
User profiles control wake word, enabled plugins, confidence thresholds, and automation level.

👀 Visible Autonomous Execution
Actions such as browser interaction and option selection are performed visibly, making the system feel truly autonomous.

🔌 Extensible & Scalable Design
Designed to grow from a single MCQ-solver plugin (Phase 1) into a general-purpose personal AI agent.

🏗️ Project Philosophy

Persona is built as a platform first, feature second.

The core agent handles listening, reasoning, and orchestration.

Plugins define what the agent can do.

Voice is just an interface, not the logic.

The system is designed to evolve with new skills over time.

🚀 Phase 1 Focus

Core agent framework

Custom wake-word activation

Voice command handling

MCQ Solver plugin (demonstration capability)

Future phases introduce additional plugins, memory, learning, and advanced planning.

🎯 Use Cases

Practice MCQ solving

Study assistance

Intelligent browser interaction

Foundation for future personal AI assistants
