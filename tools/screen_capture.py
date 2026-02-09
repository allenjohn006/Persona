"""
Screen Capture Tool - Captures screen areas and extracts text
Uses PIL for screenshots and Tesseract for OCR (Optical Character Recognition)
"""
import pyautogui
import pytesseract
from PIL import Image
import numpy as np
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def capture_screen_area(x: int, y: int, width: int, height: int) -> Image:
    """
    Capture a specific area of the screen
    
    Args:
        x: Left coordinate
        y: Top coordinate
        width: Width of capture area
        height: Height of capture area
        
    Returns:
        PIL Image object of captured area
    """
    try:
        # Use pyautogui to capture screen region
        # Returns PIL Image object
        screenshot = pyautogui.screenshot(region=(x, y, width, height))
        
        logger.info(f"📸 Captured screen area: {width}x{height} at ({x},{y})")
        return screenshot
        
    except Exception as e:
        logger.error(f"❌ Screen capture failed: {e}")
        return None


def capture_full_screen() -> Image:
    """
    Capture the entire screen
    
    Returns:
        PIL Image object of full screen
    """
    try:
        # Capture entire screen
        screenshot = pyautogui.screenshot()
        
        screen_width, screen_height = screenshot.size
        logger.info(f"📸 Captured full screen: {screen_width}x{screen_height}")
        return screenshot
        
    except Exception as e:
        logger.error(f"❌ Full screen capture failed: {e}")
        return None


def extract_text_from_image(image: Image, config: str = '--psm 6') -> str:
    """
    Extract text from image using Tesseract OCR
    
    Args:
        image: PIL Image object to process
        config: Tesseract configuration string
                --psm 6 = Assume uniform block of text
                --psm 3 = Fully automatic page segmentation
                --psm 11 = Sparse text, no particular order
    
    Returns:
        str: Extracted text from image
    """
    if not image:
        logger.error("❌ No image provided for text extraction")
        return ""
    
    try:
        # Convert image to RGB if needed (Tesseract requirement)
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Use Tesseract to extract text from image
        # config parameter controls how Tesseract processes the image
        text = pytesseract.image_to_string(image, config=config)
        
        # Clean up extracted text
        text = text.strip()
        
        # Log first 100 characters of extracted text
        preview = text[:100] + "..." if len(text) > 100 else text
        logger.info(f"📝 Extracted text: {preview}")
        
        return text
        
    except Exception as e:
        logger.error(f"❌ Text extraction failed: {e}")
        return ""


def save_screenshot(image: Image, filename: str) -> bool:
    """
    Save screenshot to file
    
    Args:
        image: PIL Image to save
        filename: Path where to save the image
        
    Returns:
        bool: True if saved successfully
    """
    try:
        # Create directory if it doesn't exist
        Path(filename).parent.mkdir(parents=True, exist_ok=True)
        
        # Save image
        image.save(filename)
        logger.info(f"💾 Screenshot saved: {filename}")
        return True
        
    except Exception as e:
        logger.error(f"❌ Failed to save screenshot: {e}")
        return False


def find_text_on_screen(search_text: str, confidence: float = 0.8) -> tuple:
    """
    Find text on screen and return its coordinates
    Uses OCR to locate specific text
    
    Args:
        search_text: Text to search for
        confidence: Confidence threshold (0-1)
        
    Returns:
        tuple: (x, y) coordinates of text center, or None if not found
    """
    try:
        # Capture full screen
        screenshot = capture_full_screen()
        if not screenshot:
            return None
        
        # Extract all text with bounding boxes
        # image_to_data returns detailed information including coordinates
        data = pytesseract.image_to_data(screenshot, output_type=pytesseract.Output.DICT)
        
        # Search for matching text
        for i, text in enumerate(data['text']):
            # Check if this text matches what we're looking for
            if search_text.lower() in text.lower():
                # Get confidence score
                conf = float(data['conf'][i])
                
                # Check if confidence meets threshold
                if conf >= confidence * 100:  # Tesseract uses 0-100 scale
                    # Calculate center coordinates
                    x = data['left'][i] + data['width'][i] // 2
                    y = data['top'][i] + data['height'][i] // 2
                    
                    logger.info(f"✅ Found '{search_text}' at ({x}, {y})")
                    return (x, y)
        
        logger.warning(f"❌ Text '{search_text}' not found on screen")
        return None
        
    except Exception as e:
        logger.error(f"❌ Text search failed: {e}")
        return None


# Test code - runs when file is executed directly
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    print("🧪 Testing Screen Capture Tool")
    
    # Test 1: Capture full screen
    print("\n1️⃣ Capturing full screen...")
    full_screen = capture_full_screen()
    if full_screen:
        print("✅ Full screen captured")
        save_screenshot(full_screen, "test_fullscreen.png")
    
    # Test 2: Capture area (top-left quarter)
    print("\n2️⃣ Capturing screen area...")
    screen_width, screen_height = pyautogui.size()
    area = capture_screen_area(0, 0, screen_width//2, screen_height//2)
    if area:
        print("✅ Area captured")
        save_screenshot(area, "test_area.png")
    
    # Test 3: Extract text
    print("\n3️⃣ Extracting text from capture...")
    if area:
        text = extract_text_from_image(area)
        print(f"✅ Text extracted: {len(text)} characters")
        print(f"Preview: {text[:200]}")
