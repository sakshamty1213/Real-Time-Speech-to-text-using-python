#!/usr/bin/env python3
"""
Microphone Test Utility
Tests if your microphone and audio setup is working properly
"""

import sys

def test_imports():
    """Test if required libraries are installed"""
    print("=== Testing Library Imports ===")

    try:
        import speech_recognition as sr
        print("✓ SpeechRecognition library imported successfully")
        print(f"  Version: {sr.__version__}")
    except ImportError as e:
        print(f"✗ Failed to import SpeechRecognition: {e}")
        return False

    try:
        import pyaudio
        print("✓ PyAudio library imported successfully")
        print(f"  Version: {pyaudio.__version__}")
    except ImportError as e:
        print(f"✗ Failed to import PyAudio: {e}")
        print("  Install with: pip install pyaudio")
        return False

    return True

def list_microphones():
    """List available microphones"""
    print("\n=== Available Microphones ===")

    try:
        import speech_recognition as sr

        mic_list = sr.Microphone.list_microphone_names()

        if not mic_list:
            print("No microphones found!")
            return False

        for i, mic_name in enumerate(mic_list):
            print(f"{i}: {mic_name}")

        return True

    except Exception as e:
        print(f"Error listing microphones: {e}")
        return False

def test_microphone_access():
    """Test if microphone can be accessed"""
    print("\n=== Testing Microphone Access ===")

    try:
        import speech_recognition as sr

        # Create recognizer and microphone objects
        recognizer = sr.Recognizer()
        microphone = sr.Microphone()

        print("✓ Microphone object created successfully")

        # Test accessing microphone
        with microphone as source:
            print("✓ Microphone accessed successfully")
            print("  Adjusting for ambient noise... (2 seconds)")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            print("✓ Ambient noise adjustment completed")

        return True

    except Exception as e:
        print(f"✗ Microphone access failed: {e}")
        print("  Make sure your microphone is connected and not being used by another app")
        return False

def run_full_test():
    """Run all tests"""
    print("🎤 MICROPHONE AND SPEECH RECOGNITION TEST")
    print("=" * 50)

    tests = [
        ("Library Imports", test_imports),
        ("Microphone Listing", list_microphones),
        ("Microphone Access", test_microphone_access),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} failed")
        except KeyboardInterrupt:
            print("\nTest interrupted by user")
            break
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")

    print("\n" + "=" * 50)
    print(f"TEST RESULTS: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! Your setup is ready for speech recognition.")
        print("\nYou can now run:")
        print("  python simple_speech_to_text.py")
        print("  python speech_to_text.py")
    else:
        print("⚠️  Some tests failed. Check the error messages above.")
        print("\nTry running the setup script: python setup.py")

    return passed == total

def main():
    """Main function"""
    run_full_test()

if __name__ == "__main__":
    main()
