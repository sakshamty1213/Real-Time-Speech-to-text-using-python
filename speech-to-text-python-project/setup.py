#!/usr/bin/env python3
"""
Setup script for Speech to Text project
Helps with installation of dependencies
"""

import subprocess
import sys
import platform

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except subprocess.CalledProcessError:
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 6):
        print("Error: Python 3.6 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    return True

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")

    # List of required packages
    packages = [
        "SpeechRecognition>=3.10.0",
        "pyaudio"
    ]

    success = True
    for package in packages:
        print(f"Installing {package}...")
        if install_package(package):
            print(f"✓ {package} installed successfully")
        else:
            print(f"✗ Failed to install {package}")
            success = False

    return success

def install_pyaudio_dependencies():
    """Install PyAudio dependencies based on operating system"""
    os_name = platform.system().lower()

    print(f"Detected OS: {os_name}")

    if os_name == "windows":
        print("For Windows: PyAudio should install automatically with pip")
        print("If you get errors, try: pip install pipwin && pipwin install pyaudio")

    elif os_name == "darwin":  # macOS
        print("For macOS, you might need to install portaudio first:")
        print("Run: brew install portaudio")
        print("Then: pip install pyaudio")

    elif os_name == "linux":
        print("For Linux, you might need to install system dependencies:")
        print("Ubuntu/Debian: sudo apt-get install python3-pyaudio")
        print("Or: sudo apt-get install portaudio19-dev python3-all-dev")
        print("Then: pip install pyaudio")

def test_installation():
    """Test if the installation was successful"""
    print("\nTesting installation...")

    try:
        import speech_recognition as sr
        print("✓ SpeechRecognition imported successfully")
    except ImportError:
        print("✗ Failed to import SpeechRecognition")
        return False

    try:
        import pyaudio
        print("✓ PyAudio imported successfully")
    except ImportError:
        print("✗ Failed to import PyAudio")
        print("Check the OS-specific instructions above")
        return False

    try:
        # Test microphone access
        r = sr.Recognizer()
        mic = sr.Microphone()
        print("✓ Microphone access available")
    except Exception as e:
        print(f"⚠ Microphone test failed: {e}")
        print("Make sure your microphone is connected and working")

    return True

def main():
    print("=== Speech to Text Setup ===")
    print("This script will help you set up the required dependencies.\n")

    # Check Python version
    if not check_python_version():
        sys.exit(1)

    # Show OS-specific instructions
    install_pyaudio_dependencies()
    print()

    # Ask user if they want to proceed
    response = input("Do you want to install the required packages? (y/N): ").strip().lower()
    if response not in ['y', 'yes']:
        print("Installation cancelled.")
        sys.exit(0)

    # Install dependencies
    if install_dependencies():
        print("\n✓ All packages installed successfully!")
    else:
        print("\n✗ Some packages failed to install.")
        print("Check the error messages above and try manual installation.")
        sys.exit(1)

    # Test installation
    if test_installation():
        print("\n🎉 Setup completed successfully!")
        print("You can now run the speech recognition scripts:")
        print("  python simple_speech_to_text.py")
        print("  python speech_to_text.py")
    else:
        print("\n⚠ Setup completed with warnings.")
        print("Some features might not work properly.")

if __name__ == "__main__":
    main()
