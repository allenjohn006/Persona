"""
Browser Automation - Click MCQ answers using Playwright
"""

import logging
from typing import Optional, List
from playwright.sync_api import sync_playwright, Page, Browser
import time

logger = logging.getLogger(__name__)


class BrowserAutomation:
    """
    Automates browser interaction for MCQ solving
    Uses Playwright for reliable element interaction
    """
    
    def __init__(self):
        """Initialize browser automation"""
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        self.playwright = None
        logger.info("Browser automation initialized")
    
    def open_browser(self, url: str = None) -> bool:
        """
        Open browser
        
        Args:
            url: URL to open (optional)
            
        Returns:
            True if successful
        """
        try:
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=False)
            self.page = self.browser.new_page()
            
            if url:
                self.page.goto(url)
                logger.info(f"Opened URL: {url}")
            
            logger.info("Browser opened")
            return True
        
        except Exception as e:
            logger.error(f"Error opening browser: {e}")
            return False
    
    def find_and_click_option(self, option_text: str) -> bool:
        """
        Find text on page and click associated option/radio button
        
        Args:
            option_text: Text of the option to click (e.g., "Option A")
            
        Returns:
            True if clicked successfully
        """
        try:
            if not self.page:
                logger.warning("Browser not open")
                return False
            
            logger.info(f"Looking for option: {option_text}")
            
            # Try multiple selectors to find the option
            selectors_to_try = [
                f"text={option_text}",
                f"label >> text={option_text}",
                f"div >> text={option_text}",
                f"span >> text={option_text}",
            ]
            
            for selector in selectors_to_try:
                try:
                    element = self.page.query_selector(selector)
                    if element:
                        # Click on the element or its parent
                        element.click()
                        logger.info(f"✅ Clicked: {option_text}")
                        time.sleep(0.3)
                        return True
                except:
                    continue
            
            logger.warning(f"Could not find option: {option_text}")
            return False
        
        except Exception as e:
            logger.error(f"Error clicking option: {e}")
            return False
    
    def click_submit_button(self, button_text: str = "Submit") -> bool:
        """
        Find and click submit button
        
        Args:
            button_text: Button text to look for
            
        Returns:
            True if clicked
        """
        try:
            if not self.page:
                return False
            
            logger.info(f"Looking for {button_text} button")
            
            # Try different selectors
            selectors = [
                f"button >> text={button_text}",
                f"input[type='submit']",
                f"button[type='submit']",
            ]
            
            for selector in selectors:
                try:
                    element = self.page.query_selector(selector)
                    if element:
                        element.click()
                        logger.info(f"✅ Clicked {button_text} button")
                        time.sleep(0.5)
                        return True
                except:
                    continue
            
            return False
        
        except Exception as e:
            logger.error(f"Error clicking submit: {e}")
            return False
    
    def get_all_text(self) -> str:
        """Get all text from current page"""
        try:
            if not self.page:
                return ""
            
            return self.page.inner_text("body")
        except Exception as e:
            logger.error(f"Error getting page text: {e}")
            return ""
    
    def find_questions(self) -> List[dict]:
        """
        Find MCQ questions on page
        
        Returns:
            List of question dictionaries
        """
        try:
            if not self.page:
                return []
            
            text = self.get_all_text()
            # Parse text to extract questions
            questions = self._parse_questions_from_text(text)
            
            return questions
        
        except Exception as e:
            logger.error(f"Error finding questions: {e}")
            return []
    
    def _parse_questions_from_text(self, text: str) -> List[dict]:
        """Parse questions from page text"""
        questions = []
        lines = text.split('\n')
        
        current_q = None
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Question starts with number
            if line and line[0].isdigit() and '.' in line[:3]:
                if current_q:
                    questions.append(current_q)
                current_q = {
                    'number': len(questions) + 1,
                    'text': line,
                    'options': []
                }
            
            # Options
            elif current_q and line and line[0] in 'ABCD' and ')' in line[:3]:
                current_q['options'].append(line)
        
        if current_q:
            questions.append(current_q)
        
        return questions
    
    def close(self):
        """Close browser"""
        try:
            if self.page:
                self.page.close()
            if self.browser:
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
            logger.info("Browser closed")
        except Exception as e:
            logger.error(f"Error closing browser: {e}")
