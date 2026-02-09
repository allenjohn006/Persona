"""
Real-time Visual Logger - Shows agent actions on screen
"""

import logging
import time
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)


class ScreenLogger:
    """Displays agent actions visually in terminal"""
    
    def __init__(self):
        """Initialize visual logger"""
        self.action_count = 0
        self._print_header()
    
    def _print_header(self):
        """Print header"""
        print("\n" + "="*70)
        print("🤖 JARVIS PHASE 1 - MCQ SOLVER (AUTONOMOUS MODE)")
        print("="*70 + "\n")
    
    def log_action(self, action: str, status: str = "🔄", details: str = ""):
        """
        Log action with visual indicator
        
        Args:
            action: Action description
            status: Status emoji
            details: Additional details
        """
        self.action_count += 1
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        msg = f"[{timestamp}] {status} [{self.action_count}] {action}"
        if details:
            msg += f" → {details}"
        
        print(msg)
        logger.info(msg)
    
    def log(self, message: str, color: str = "white", size: int = 12):
        """
        Log message with optional color (for compatibility)
        
        Args:
            message: Message to log
            color: Color name (ignored in console, for future enhancement)
            size: Font size (ignored in console, for future enhancement)
        """
        print(message)
        logger.info(message)
    
    def log_question(self, question_num: int, question_text: str):
        """Log question being processed"""
        print(f"\n📖 Question {question_num}:")
        print(f"   {question_text[:100]}...")
    
    def log_options(self, options: list):
        """Log MCQ options"""
        print("   Options:")
        for i, opt in enumerate(options, 1):
            print(f"      {opt}")
    
    def log_gpt_answer(self, answer: str, confidence: float = 0.0):
        """Log GPT answer"""
        confidence_bar = "█" * int(confidence * 10) + "░" * (10 - int(confidence * 10))
        print(f"   🤖 GPT Answer: {answer}")
        if confidence:
            print(f"   Confidence: [{confidence_bar}] {confidence*100:.0f}%")
    
    def log_click(self, answer: str, location: tuple = None):
        """Log clicking action"""
        loc_str = f" at {location}" if location else ""
        print(f"   ✅ Clicking: {answer}{loc_str}")
    
    def log_success(self, message: str):
        """Log success"""
        print(f"\n✅ {message}")
        logger.info(f"SUCCESS: {message}")
    
    def log_error(self, message: str):
        """Log error"""
        print(f"\n❌ {message}")
        logger.error(f"ERROR: {message}")
    
    def log_progress(self, current: int, total: int):
        """Log progress bar"""
        percent = (current / total) * 100
        filled = int(20 * current / total)
        bar = "█" * filled + "░" * (20 - filled)
        print(f"   Progress: [{bar}] {current}/{total} ({percent:.0f}%)")
    
    def log_summary(self, total_questions: int, correct: int, time_taken: float):
        """Log completion summary"""
        accuracy = (correct / total_questions * 100) if total_questions > 0 else 0
        
        print("\n" + "="*70)
        print("📊 SUMMARY")
        print("="*70)
        print(f"✅ Total Questions: {total_questions}")
        print(f"✅ Correct Answers: {correct}")
        print(f"✅ Accuracy: {accuracy:.1f}%")
        print(f"⏱️  Time Taken: {time_taken:.2f} seconds")
        print("="*70 + "\n")


class ConsoleUI:
    """Simple console UI for user interaction"""
    
    @staticmethod
    def get_confirmation(prompt: str = "Continue?") -> bool:
        """Get user confirmation"""
        response = input(f"\n❓ {prompt} (y/n): ").strip().lower()
        return response in ['y', 'yes']
    
    @staticmethod
    def display_waiting():
        """Show waiting animation"""
        print("⏳ Processing", end="", flush=True)
        for _ in range(3):
            time.sleep(0.3)
            print(".", end="", flush=True)
        print(" Done!")
    
    @staticmethod
    def display_menu(options: list) -> int:
        """Display menu and get choice"""
        print("\n📋 Menu:")
        for i, opt in enumerate(options, 1):
            print(f"  {i}. {opt}")
        
        while True:
            try:
                choice = int(input("Choose option (number): "))
                if 1 <= choice <= len(options):
                    return choice - 1
            except ValueError:
                pass
            print("❌ Invalid choice")
