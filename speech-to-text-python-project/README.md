# Real-Time Speech to Text Python Project

A simple Python project that converts speech to text in real-time using basic libraries. This project is designed to be beginner-friendly and doesn't use advanced or complex technologies.

## Features

- **Real-time speech recognition** - Converts speech to text as you speak
- **Simple setup** - Uses basic, well-documented libraries
- **Cross-platform** - Works on Windows, macOS, and Linux
- **Free to use** - Uses Google's free speech recognition API
- **Two versions included**:
  - Simple version for beginners
  - Advanced real-time version with continuous listening

## Requirements

- Python 3.6 or higher
- Internet connection (for Google Speech Recognition API)
- Working microphone

## Installation

### Automatic Setup (Recommended)

1. **Download or clone this project**
2. **Run the setup script**:
   ```bash
   python setup.py
   ```
   This will automatically install all required dependencies and test your setup.

### Manual Setup

1. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Install system dependencies (if needed)**:

   **Windows:**
   - PyAudio should install automatically
   - If you get errors, try:
     ```bash
     pip install pipwin
     pipwin install pyaudio
     ```

   **macOS:**
   ```bash
   brew install portaudio
   pip install pyaudio
   ```

   **Linux (Ubuntu/Debian):**
   ```bash
   sudo apt-get install python3-pyaudio
   # OR
   sudo apt-get install portaudio19-dev python3-all-dev
   pip install pyaudio
   ```

## Usage

### Simple Version (Recommended for beginners)

```bash
python simple_speech_to_text.py
```

This version offers two modes:
1. **One-time recognition** - Listen once and convert to text
2. **Continuous recognition** - Keep listening and converting speech

### Advanced Real-Time Version

```bash
python speech_to_text.py
```

This version provides:
- Continuous background listening
- Real-time processing in separate threads
- Better performance for long sessions

## How It Works

The project uses:

1. **SpeechRecognition library** - A simple Python library that wraps multiple speech recognition APIs
2. **PyAudio** - For accessing your computer's microphone
3. **Google Web Speech API** - Free speech recognition service (requires internet)

### Simple Flow:
1. Program accesses your microphone using PyAudio
2. Records audio when you speak
3. Sends audio to Google's speech recognition service
4. Displays the recognized text

## Troubleshooting

### Common Issues:

**"ModuleNotFoundError: No module named 'pyaudio'"**
- Run the setup script: `python setup.py`
- Or install manually following the OS-specific instructions above

**"Could not understand audio"**
- Speak more clearly and closer to the microphone
- Reduce background noise
- Check if your microphone is working properly

**"Could not request results from Google Speech Recognition service"**
- Check your internet connection
- Google's free service has usage limits

**Microphone not detected**
- Make sure your microphone is connected and enabled
- Check system audio settings
- Try running: `python test_microphone.py`

### Testing Your Setup

```bash
python test_microphone.py
```

## Files Included

- `speech_to_text.py` - Advanced real-time speech recognition
- `simple_speech_to_text.py` - Beginner-friendly version with options
- `setup.py` - Automatic installation and setup script
- `test_microphone.py` - System testing utility
- `requirements.txt` - List of required Python packages
- `README.md` - This documentation file

## Limitations

- **Internet required** - Uses Google's online speech recognition
- **Usage limits** - Google's free API has daily limits
- **Language** - Default is English (can be changed in code)
- **Accuracy** - Depends on microphone quality and background noise

## Customization

### Change Language

In the scripts, modify the `recognize_google()` function:

```python
# For Spanish
text = recognizer.recognize_google(audio, language="es-ES")

# For French  
text = recognizer.recognize_google(audio, language="fr-FR")

# For German
text = recognizer.recognize_google(audio, language="de-DE")
```

### Adjust Sensitivity

Modify the `adjust_for_ambient_noise()` duration:

```python
# More sensitive (shorter adjustment)
recognizer.adjust_for_ambient_noise(source, duration=1)

# Less sensitive (longer adjustment)
recognizer.adjust_for_ambient_noise(source, duration=5)
```

## Next Steps

Once you have this working, you could:

1. **Add text-to-speech** to make it interactive
2. **Save transcriptions** to files
3. **Add voice commands** to control your computer
4. **Use offline recognition** with libraries like Vosk
5. **Build a voice assistant** by adding response logic

## License

This project is open source and available under the MIT License.

## Acknowledgments

- **SpeechRecognition library** by Anthony Zhang
- **PyAudio** by Hubert Pham  
- **Google Web Speech API** for free speech recognition
