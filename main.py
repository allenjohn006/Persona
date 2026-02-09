#!/usr/bin/env python3
"""
JARVIS AI Agent - Main Entry Point
Modular AI assistant with plugin architecture
"""

import os
import sys
import yaml
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from core import JARVISAgent, TaskPlanner, Memory
from plugins import MCQSolver, PDFReader, EmailBot


def load_config(config_path: str = "config/profile.yaml") -> dict:
    """Load configuration from YAML file"""
    try:
        with open(config_path, 'r') as f:
            return yaml.safe_load(f) or {}
    except FileNotFoundError:
        logger.warning(f"Config not found: {config_path}. Using defaults.")
        return {}
    except Exception as e:
        logger.error(f"Error loading config: {e}")
        return {}


def main():
    """Main entry point"""
    logger.info("=" * 60)
    logger.info("JARVIS AI Agent Starting...")
    logger.info("=" * 60)
    
    # Load configuration
    config = load_config()
    
    # Initialize core components
    logger.info("Initializing core components...")
    agent = JARVISAgent(config)
    planner = TaskPlanner()
    memory = Memory()
    
    # Register plugins
    logger.info("Loading plugins...")
    mcq_solver = MCQSolver(config.get('mcq_solver'))
    pdf_reader = PDFReader(config.get('pdf_reader'))
    email_bot = EmailBot(config.get('email_bot'))
    
    agent.register_plugin('mcq_solver', mcq_solver)
    agent.register_plugin('pdf_reader', pdf_reader)
    agent.register_plugin('email_bot', email_bot)
    
    # Start agent
    agent.start()
    
    # Display status
    status = agent.get_status()
    logger.info(f"Agent Status: {status}")
    logger.info(f"Memory Status: {memory.get_summary()}")
    
    # Example usage
    logger.info("\n" + "=" * 60)
    logger.info("Example: Planning an MCQ task")
    logger.info("=" * 60)
    
    task = "Solve MCQ questions from quiz"
    steps = planner.plan_task(task)
    logger.info(f"Task: {task}")
    logger.info(f"Planned steps: {len(steps)}")
    for step in steps:
        logger.info(f"  Step {step['step']}: {step['action']} [{step['plugin']}]")
    
    # Store in memory
    memory.add_to_history({
        'action': 'task_planned',
        'task': task,
        'steps': len(steps)
    })
    
    logger.info("\n" + "=" * 60)
    logger.info("JARVIS AI Agent Ready!")
    logger.info("=" * 60)
    
    # Keep running
    try:
        input("\nPress Enter to stop JARVIS...\n")
    except KeyboardInterrupt:
        logger.info("\nInterrupted by user")
    finally:
        agent.stop()
        logger.info("JARVIS AI Agent stopped")


if __name__ == "__main__":
    main()
