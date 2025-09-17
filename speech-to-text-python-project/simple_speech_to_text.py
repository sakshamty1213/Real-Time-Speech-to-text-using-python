import speech_recognition as sr
import time

def simple_speech_to_text():
    """Simple speech to text function - speaks once and converts"""
    # Initialize recognizer
    recognizer = sr.Recognizer()

    # Initialize microphone
    microphone = sr.Microphone()

    print("=== Simple Speech to Text ===")
    print("This will listen for a few seconds and convert your speech to text.\n")

    # Adjust for ambient noise
    print("Adjusting for background noise... Please wait.")
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)

    print("Ready! Please speak clearly...")

    # Listen for audio
    with microphone as source:
        print("Listening...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

    print("Processing...")

    try:
        # Recognize speech using Google Web Speech API
        text = recognizer.recognize_google(audio)
        print(f"\nYou said: '{text}'")

    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def continuous_listening():
    """Continuous listening version"""
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    print("=== Continuous Speech to Text ===")
    print("This will continuously listen and convert speech to text.")
    print("Press Ctrl+C to stop\n")

    # Adjust for ambient noise
    print("Adjusting for background noise...")
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)

    print("Ready! Start speaking...")

    try:
        while True:
            with microphone as source:
                try:
                    # Listen for audio with a timeout
                    audio = recognizer.listen(source, timeout=1, phrase_time_limit=5)

                    # Try to recognize the speech
                    text = recognizer.recognize_google(audio)
                    print(f"You said: {text}")

                except sr.WaitTimeoutError:
                    # No speech detected, continue listening
                    pass
                except sr.UnknownValueError:
                    print("Could not understand audio")
                except sr.RequestError as e:
                    print(f"Error with recognition service: {e}")
                    break

    except KeyboardInterrupt:
        print("\nStopping...")

def main():
    print("Choose an option:")
    print("1. Simple one-time speech recognition")
    print("2. Continuous speech recognition")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        simple_speech_to_text()
    elif choice == "2":
        continuous_listening()
    else:
        print("Invalid choice. Running simple version...")
        simple_speech_to_text()

if __name__ == "__main__":
    main()
