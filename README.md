# Persona - Voice-Activated, Personalized AI Agent Framework

Persona is a modular, voice-activated AI agent framework that behaves like a personal autonomous assistant. It listens for a custom wake word, understands spoken commands, and executes tasks visibly on the user's system, creating the feeling that the laptop itself is working autonomously. The design prioritizes adaptability, personalization, and extensibility, so new capabilities are added as plugins without changing the core agent.

## Key Features

- Custom wake word activation using Porcupine for offline, low-latency detection (e.g., "Hey Allen").
- Plugin-based architecture where each capability is an independent plugin.
- LLM-driven reasoning that plans and decides, not just generates text.
- Personalized behavior via profiles (wake word, enabled plugins, confidence thresholds, automation level).
- Visible autonomous execution with on-screen actions and interaction.
- Extensible design that grows from Phase 1 into a full personal AI assistant.

## Project Philosophy

- Platform first, features second.
- The core agent handles listening, reasoning, and orchestration.
- Plugins define what the agent can do.
- Voice is an interface, not the logic.
- Built to evolve with new skills over time.

## Phase 1 Focus

- Core agent framework.
- Custom wake word activation.
- Voice command handling.
- MCQ Solver plugin (demonstration capability).

## Use Cases

- Practice MCQ solving.
- Study assistance.
- Intelligent browser interaction.
- Foundation for future personal AI assistants.
