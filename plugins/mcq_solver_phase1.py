"""
MCQ Solver Plugin - Phase 1
Visually automates MCQ solving using ChatGPT website
"""
import pyautogui
import time
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from tools.screen_capture import capture_screen_area, extract_text_from_image
from ui.screen_logger import ScreenLogger

class MCQSolverPhase1:
    """Solves MCQs by visually interacting with ChatGPT website"""
    
    def __init__(self):
        self.logger = ScreenLogger()
        self.browser = None
        self.page = None
        
    def open_chatgpt(self):
        """Open ChatGPT in browser with visual feedback"""
        self.logger.log("🌐 Opening ChatGPT...", color="blue")
        
        playwright = sync_playwright().start()
        self.browser = playwright.chromium.launch(headless=False, slow_mo=500)
        self.page = self.browser.new_page()
        
        # Navigate to ChatGPT
        self.page.goto("https://chat.openai.com")
        self.logger.log("✅ ChatGPT opened", color="green")
        time.sleep(2)
        
    def solve_mcq_question(self, question_text: str, options: list):
        """
        Send question to ChatGPT and get answer
        
        Args:
            question_text: The MCQ question
            options: List of answer options
        """
        self.logger.log(f"❓ Question: {question_text}", color="yellow")
        
        # Format prompt for ChatGPT
        prompt = f"""Answer this multiple choice question. Only respond with the letter (A, B, C, or D):

Question: {question_text}

Options:
{chr(10).join([f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)])}

Answer with just the letter:"""

        self.logger.log("⌨️  Typing question to ChatGPT...", color="blue")
        
        # Find and click textarea
        textarea = self.page.locator('textarea[placeholder*="Message"]').first
        textarea.click()
        time.sleep(0.5)
        
        # Type the prompt (visible typing)
        textarea.fill(prompt)
        time.sleep(1)
        
        # Press enter to send
        self.logger.log("📤 Sending to ChatGPT...", color="blue")
        self.page.keyboard.press("Enter")
        
        # Wait for response (with visual feedback)
        self.logger.log("⏳ Waiting for GPT response...", color="cyan")
        time.sleep(5)  # Wait for response to generate
        
        # Extract answer from last message
        messages = self.page.locator('div[data-message-author-role="assistant"]').all()
        if messages:
            answer_text = messages[-1].inner_text()
            self.logger.log(f"🤖 GPT Answer: {answer_text}", color="green")
            
            # Extract just the letter
            answer_letter = answer_text.strip()[0].upper()
            return answer_letter
        
        return None
    
    def click_answer_on_quiz(self, answer_letter: str):
        """
        Visually click the answer option on the quiz page
        Uses pyautogui to click based on screen position
        """
        self.logger.log(f"🖱️  Clicking option {answer_letter}...", color="magenta")
        
        # Map letter to option number (A=0, B=1, C=2, D=3)
        option_index = ord(answer_letter) - ord('A')
        
        # You'll need to calibrate these positions based on your quiz layout
        # For now, we'll use relative positioning
        screen_width, screen_height = pyautogui.size()
        
        # Assuming quiz is on left half, ChatGPT on right half
        quiz_x = screen_width // 4  # Center of left half
        
        # Vertical positions for options (adjust based on your quiz)
        base_y = screen_height // 2
        option_spacing = 60
        option_y = base_y + (option_index * option_spacing)
        
        # Move mouse visibly
        pyautogui.moveTo(quiz_x, option_y, duration=0.5)
        time.sleep(0.3)
        pyautogui.click()
        
        self.logger.log(f"✅ Clicked option {answer_letter}", color="green")
    
    def solve_all_questions(self):
        """Main automation loop - solves all MCQs on screen"""
        self.logger.log("🚀 Starting MCQ Solver - Phase 1", color="cyan", size=20)
        
        # Step 1: Open ChatGPT
        self.open_chatgpt()
        
        # Step 2: Capture quiz screen (left half assumed)
        self.logger.log("📸 Analyzing quiz questions...", color="blue")
        time.sleep(2)
        
        # Capture left half of screen where quiz is
        screen_width, screen_height = pyautogui.size()
        quiz_image = capture_screen_area(0, 0, screen_width//2, screen_height)
        
        # Extract text from quiz
        quiz_text = extract_text_from_image(quiz_image)
        
        # Step 3: Parse questions (simple parsing - can be enhanced)
        questions = self._parse_questions(quiz_text)
        
        if not questions:
            self.logger.log("❌ No questions found!", color="red")
            return
        
        self.logger.log(f"📋 Found {len(questions)} questions", color="green")
        
        # Step 4: Solve each question
        results = []
        for i, (question, options) in enumerate(questions, 1):
            self.logger.log(f"━━━━━━ Question {i}/{len(questions)} ━━━━━━", color="yellow")
            
            # Get answer from ChatGPT
            answer = self.solve_mcq_question(question, options)
            
            if answer:
                # Click the answer on quiz
                self.click_answer_on_quiz(answer)
                results.append((question, answer, "✅"))
                time.sleep(1)
            else:
                results.append((question, "?", "❌"))
            
            time.sleep(2)  # Pause between questions
        
        # Step 5: Show summary
        self._show_summary(results)
        
        # Step 6: Wait for manual submit
        self.logger.log("📤 Please review and click SUBMIT when ready", color="cyan", size=16)
        input("Press Enter after submitting...")
        
        # Cleanup
        if self.browser:
            self.browser.close()
    
    def _parse_questions(self, text: str) -> list:
        """
        Parse questions from extracted text
        Returns list of (question, [options]) tuples
        
        Simple implementation - can be enhanced with better parsing
        """
        # This is a simplified parser
        # You may need to adjust based on your quiz format
        questions = []
        
        # Split by question numbers or patterns
        lines = text.split('\n')
        current_question = None
        current_options = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Detect question (contains '?')
            if '?' in line:
                if current_question:
                    questions.append((current_question, current_options))
                current_question = line
                current_options = []
            
            # Detect option (starts with A, B, C, D)
            elif line and line[0] in 'ABCD' and len(line) > 2:
                current_options.append(line[2:].strip())
        
        # Add last question
        if current_question:
            questions.append((current_question, current_options))
        
        return questions
    
    def _show_summary(self, results: list):
        """Display final summary"""
        self.logger.log("\n" + "="*50, color="cyan")
        self.logger.log("📊 QUIZ SUMMARY", color="cyan", size=18)
        self.logger.log("="*50, color="cyan")
        
        for i, (question, answer, status) in enumerate(results, 1):
            short_q = question[:50] + "..." if len(question) > 50 else question
            self.logger.log(f"{i}. {short_q}", color="white")
            self.logger.log(f"   Answer: {answer} {status}", color="green" if status == "✅" else "red")
        
        self.logger.log("="*50, color="cyan")

def run():
    """Entry point for MCQ solver"""
    solver = MCQSolverPhase1()
    solver.solve_all_questions()

if __name__ == "__main__":
    run()
