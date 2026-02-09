"""
JARVIS Phase 1 - MCQ Solver with Visual Automation
Listens for "whats up shorty", then solves MCQs using ChatGPT website
"""
import sys
from pathlib import Path

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

from voice.wake_word_detector import WakeWordDetector
from voice.voice_command_listener import VoiceCommandListener
from plugins.mcq_solver_phase1 import MCQSolverPhase1
from ui.screen_logger import ScreenLogger

def main():
    logger = ScreenLogger()
    
    # Banner
    logger.log("="*60, color="cyan")
    logger.log("🤖 JARVIS PHASE 1 - MCQ SOLVER", color="cyan", size=24)
    logger.log("Wake Word: 'WHATS UP SHORTY'", color="yellow", size=14)
    logger.log("="*60, color="cyan")
    
    # ============================================
    # PUT YOUR PICOVOICE API KEY HERE:
    # ============================================
    PICOVOICE_API_KEY = ""  # Paste your API key between the quotes
    # ============================================
    
    # Get Porcupine API key
    api_key = PICOVOICE_API_KEY
    
    # If not set in code, ask user to enter it
    if not api_key:
        logger.log("\n📝 Enter your Picovoice API key for wake word detection:", color="blue")
        api_key = input("API Key: ").strip()
    
    if not api_key:
        logger.log("❌ API key required for wake word detection", color="red")
        return
    
    # Initialize components
    logger.log("\n⚙️  Initializing components...", color="blue")
    wake_detector = WakeWordDetector(access_key=api_key)
    voice_listener = VoiceCommandListener()
    mcq_solver = MCQSolverPhase1()
    
    logger.log("✅ All systems ready!", color="green")
    
    try:
        while True:
            # Wait for wake word
            logger.log("\n🎤 Listening for: 'WHATS UP SHORTY'...", color="cyan")
            
            if wake_detector.listen_for_wake_word():
                logger.log("✨ Wake word detected!", color="green", size=16)
                
                # Get command
                logger.log("\n🎤 What would you like me to do?", color="yellow")
                command = voice_listener.listen()
                
                if command:
                    logger.log(f"📝 Command: {command}", color="blue")
                    
                    # Check if it's an MCQ request
                    if any(word in command.lower() for word in ['mcq', 'quiz', 'solve', 'questions']):
                        logger.log("\n🎯 Starting MCQ Solver...", color="green")
                        
                        # Open quiz page first
                        logger.log("\n📌 Please:", color="yellow", size=14)
                        logger.log("  1. Open your quiz on the LEFT half of screen", color="yellow")
                        logger.log("  2. Position quiz questions visible", color="yellow")
                        logger.log("  3. Press Enter when ready...", color="yellow")
                        input()
                        
                        # Run solver
                        mcq_solver.solve_all_questions()
                        
                        logger.log("\n✅ MCQ solving complete!", color="green", size=16)
                    else:
                        logger.log("❓ Command not recognized. Try saying 'solve the quiz'", color="red")
                else:
                    logger.log("❌ No command detected", color="red")
    
    except KeyboardInterrupt:
        logger.log("\n\n👋 Shutting down JARVIS...", color="cyan")
    finally:
        wake_detector.cleanup()

if __name__ == "__main__":
    main()
