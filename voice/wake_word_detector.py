"""
Wake Word Detector - Listens for "whats up shorty"
Uses Porcupine for local wake word detection
No internet required for wake word detection
"""

import pvporcupine
import sounddevice as sd
import numpy as np
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class WakeWordDetector:
    """Detects wake word 'whats up shorty' using Porcupine"""
    
    def __init__(self, access_key: str = None):
        """
        Initialize wake word detector
        
        Args:
            access_key: Porcupine access key (required for wake word detection)
        """
        self.access_key = access_key
        self.porcupine = None
        self.is_listening = False
        
        # Path to the wake word model file
        self.wake_word_path = Path(__file__).parent.parent / "wakeword" / "what_up_shorty.ppn"
        
        # Validate wake word file exists
        if not self.wake_word_path.exists():
            raise FileNotFoundError(f"Wake word file not found: {self.wake_word_path}")
        
        # Initialize Porcupine engine
        self._initialize_porcupine()
    
    def _initialize_porcupine(self):
        """
        Initialize the Porcupine wake word detection engine
        Sets up the audio processing pipeline
        """
        try:
            # Create Porcupine instance with custom wake word
            self.porcupine = pvporcupine.create(
                access_key=self.access_key,
                keyword_paths=[str(self.wake_word_path)]  # Path to what_up_shorty.ppn
            )
            logger.info("✅ Porcupine wake word detector initialized")
        except Exception as e:
            logger.error(f"❌ Failed to initialize Porcupine: {e}")
            raise
    
    def listen_for_wake_word(self) -> bool:
        """
        Listen for the wake word "whats up shorty"
        Blocks until wake word is detected or error occurs
        
        Returns:
            bool: True if wake word detected, False otherwise
        """
        if not self.porcupine:
            logger.error("❌ Porcupine not initialized")
            return False
        
        self.is_listening = True
        
        try:
            # Open audio stream from microphone
            # frame_length: Number of audio samples per frame
            # sample_rate: Audio sample rate required by Porcupine
            audio_stream = sd.InputStream(
                channels=1,  # Mono audio
                samplerate=self.porcupine.sample_rate,
                blocksize=self.porcupine.frame_length,
                dtype=np.int16  # 16-bit audio samples
            )
            
            with audio_stream:
                logger.info("🎤 Listening for wake word...")
                
                while self.is_listening:
                    # Read audio frame from microphone
                    audio_frame, _ = audio_stream.read(self.porcupine.frame_length)
                    
                    # Flatten the audio array for processing
                    audio_frame = audio_frame.flatten()
                    
                    # Process audio frame with Porcupine
                    # Returns index of detected keyword (0 for first/only keyword)
                    keyword_index = self.porcupine.process(audio_frame)
                    
                    # Check if wake word detected
                    if keyword_index >= 0:
                        logger.info("✨ Wake word 'WHATS UP SHORTY' detected!")
                        return True
                        
        except KeyboardInterrupt:
            logger.info("⏸️  Wake word detection stopped by user")
            raise  # Re-raise to stop the program
        except Exception as e:
            logger.error(f"❌ Error during wake word detection: {e}")
            return False
        finally:
            self.is_listening = False
        
        return False
    
    def stop_listening(self):
        """Stop listening for wake word"""
        self.is_listening = False
        logger.info("⏹️  Wake word detection stopped")
    
    def cleanup(self):
        """Clean up resources and close Porcupine"""
        if self.porcupine:
            self.porcupine.delete()
            self.porcupine = None
            logger.info("🧹 Porcupine resources cleaned up")


# Test code - runs when file is executed directly
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Test wake word detector
    print("🧪 Testing Wake Word Detector")
    print("Say: 'WHATS UP SHORTY'")
    
    # Get API key from user
    api_key = input("Enter Picovoice API key: ").strip()
    
    # Create detector and test
    detector = WakeWordDetector(access_key=api_key)
    
    try:
        detected = detector.listen_for_wake_word()
        if detected:
            print("✅ Wake word detection working!")
        else:
            print("❌ Wake word not detected")
    finally:
        detector.cleanup()
