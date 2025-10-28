import pyttsx3
import sys

def main():
    # Get text from command line argument
    if len(sys.argv) < 2:
        print("Usage: python play_sound.py <text>")
        print("Example: python play_sound.py 'Hello, World!'")
        sys.exit(1)

    text = " ".join(sys.argv[1:])

    # Initialize the text-to-speech engine
    engine = pyttsx3.init()

    # Set properties (optional)
    engine.setProperty('rate', 150)    # Speed of speech
    engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
    engine.setProperty('voice', 'com.apple.speech.synthesis.voice.moira')

    # Speak the text
    print(f"Speaking: {text}")
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    main()