import pyttsx3

def speak_text(text):
    """Simple function to speak text"""
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")
        print(f"Would say: {text}")

# Usage
# speak_text("Hello world")
# speak_text("Medication time")