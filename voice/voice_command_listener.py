"""
Voice Command Listener - Converts speech to text after wake word
Uses Google Speech Recognition for command processing
"""
import speech_recognition as sr
import logging

logger = logging.getLogger(__name__)


class VoiceCommandListener:
    """Listens for and processes voice commands after wake word detection"""
    
    def __init__(self):
        """Initialize speech recognizer"""
        # Create recognizer instance for speech-to-text
        self.recognizer = sr.Recognizer()
        
        # Adjust for ambient noise automatically
        # This improves recognition accuracy in different environments
        self.recognizer.dynamic_energy_threshold = True
        
        # Energy threshold for considering audio as speech
        # Lower = more sensitive, Higher = less sensitive to noise
        self.recognizer.energy_threshold = 4000
        
        logger.info("✅ Voice command listener initialized")
    
    def listen(self, timeout: int = 5, phrase_time_limit: int = 10) -> str:
        """
        Listen for a voice command and convert to text
        
        Args:
            timeout: Seconds to wait for speech to start
            phrase_time_limit: Maximum seconds for a single phrase
            
        Returns:
            str: Recognized command text, or None if nothing detected
        """
        try:
            # Use default microphone as audio source
            with sr.Microphone() as source:
                logger.info("🎤 Listening for command...")
                
                # Adjust for ambient noise (calibration phase)
                # This helps filter out background noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen for audio input
                # timeout: wait this long for speech to start
                # phrase_time_limit: maximum length of command
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
                
                logger.info("🔄 Processing speech...")
                
                # Use Google Speech Recognition to convert audio to text
                # This sends audio to Google's servers (requires internet)
                command = self.recognizer.recognize_google(audio)
                
                logger.info(f"✅ Recognized: {command}")
                return command.lower()  # Return lowercase for easier matching
                
        except sr.WaitTimeoutError:
            # User didn't speak within timeout period
            logger.warning("⏰ Listening timeout - no speech detected")
            return None
            
        except sr.UnknownValueError:
            # Speech was detected but couldn't be understood
            logger.warning("❓ Could not understand audio")
            return None
            
        except sr.RequestError as e:
            # Google Speech Recognition service error
            logger.error(f"❌ Speech recognition service error: {e}")
            return None
            
        except Exception as e:
            # Unexpected error
            logger.error(f"❌ Unexpected error: {e}")
            return None
    
    def listen_continuous(self, callback, stop_phrase: str = "stop listening"):
        """
        Continuously listen for commands until stop phrase is spoken
        Useful for multiple command scenarios
        
        Args:
            callback: Function to call with each recognized command
            stop_phrase: Phrase to stop continuous listening
        """
        logger.info(f"🔄 Starting continuous listening (say '{stop_phrase}' to stop)")
        
        while True:
            # Get command
            command = self.listen()
            
            # Check if stop phrase spoken
            if command and stop_phrase in command.lower():
                logger.info("⏹️  Stop phrase detected")
                break
            
            # Process command with callback
            if command:
                callback(command)


# Test code - runs when file is executed directly
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Test voice command listener
    print("🧪 Testing Voice Command Listener")
    print("Speak a command after the beep...")
    
    listener = VoiceCommandListener()
    
    # Listen for single command
    command = listener.listen()
    
    if command:
        print(f"✅ Heard: {command}")
    else:
        print("❌ No command detected")
