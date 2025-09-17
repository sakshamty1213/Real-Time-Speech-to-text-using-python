import speech_recognition as sr
import pyaudio
import threading
import time
import queue

class RealTimeSpeechToText:
    def __init__(self):
        # Initialize the recognizer and microphone
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        # Queue to store audio data
        self.audio_queue = queue.Queue()

        # Control flags
        self.is_listening = False
        self.stop_listening = False

        # Adjust for ambient noise
        print("Adjusting for ambient noise... Please wait.")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Ready for speech recognition!")

    def listen_continuously(self):
        """Continuously listen for audio input"""
        def callback(recognizer, audio):
            # Put audio data in queue for processing
            self.audio_queue.put(audio)

        # Start listening in background
        self.stop_listening = self.recognizer.listen_in_background(
            self.microphone, callback, phrase_time_limit=5
        )

        self.is_listening = True
        print("\nListening... Speak now!")
        print("Press Ctrl+C to stop\n")

    def process_audio(self):
        """Process audio from queue and convert to text"""
        while self.is_listening:
            try:
                if not self.audio_queue.empty():
                    audio = self.audio_queue.get()

                    try:
                        # Recognize speech using Google Web Speech API
                        text = self.recognizer.recognize_google(audio)
                        print(f"You said: {text}")

                    except sr.UnknownValueError:
                        print("Could not understand audio")
                    except sr.RequestError as e:
                        print(f"Could not request results; {e}")

                time.sleep(0.1)  # Small delay to prevent excessive CPU usage

            except Exception as e:
                print(f"Error processing audio: {e}")

    def start_recognition(self):
        """Start the real-time speech recognition"""
        try:
            # Start listening
            self.listen_continuously()

            # Start processing in a separate thread
            processing_thread = threading.Thread(target=self.process_audio)
            processing_thread.daemon = True
            processing_thread.start()

            # Keep the main thread alive
            while self.is_listening:
                time.sleep(0.1)

        except KeyboardInterrupt:
            print("\nStopping speech recognition...")
            self.stop_recognition()

    def stop_recognition(self):
        """Stop the speech recognition"""
        self.is_listening = False
        if self.stop_listening:
            self.stop_listening(wait_for_stop=False)
        print("Speech recognition stopped.")

def main():
    print("=== Real-Time Speech to Text ===")
    print("This program converts your speech to text in real-time.")
    print("Make sure your microphone is working properly.\n")

    # Create speech recognition instance
    speech_recognizer = RealTimeSpeechToText()

    # Start recognition
    speech_recognizer.start_recognition()

if __name__ == "__main__":
    main()
