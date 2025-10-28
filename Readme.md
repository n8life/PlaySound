# Text-to-Speech Script

## Description

`play_sound.py` is a Python script that converts text to speech using the `pyttsx3` library. It accepts text as a command-line argument and speaks it aloud using your system's text-to-speech engine.

## Features

- Cross-platform text-to-speech synthesis
- Configurable speech rate and volume
- Uses macOS native voice synthesis (Moira voice by default)
- Simple command-line interface

## Prerequisites

### Install Required Library

Before running the script, install the `pyttsx3` library:

```bash
pip install pyttsx3
```

On macOS, `pyttsx3` uses the built-in NSSpeechSynthesizer engine, so no additional dependencies are required.

## Usage

### Basic Usage

```bash
python play_sound.py "Your text here"
```

### Examples

```bash
# Simple greeting
python play_sound.py "Hello, World!"

# Multiple words without quotes
python play_sound.py Hello there everyone

# Longer sentence
python play_sound.py "This is a test of the text-to-speech engine."
```

### Without Arguments

If you run the script without providing text, it will display usage instructions:

```bash
python play_sound.py
```

Output:
```
Usage: python play_sound.py <text>
Example: python play_sound.py 'Hello, World!'
```

## Customizing Voice Settings

The script is currently configured to use the **Moira** voice at:
- **Speech rate**: 150 words per minute
- **Volume**: 0.9 (90%)

### Viewing Available Voices on Mac

To see all available voices on your Mac and change the system voice:

1. Open **System Settings** (or **System Preferences** on older macOS versions)
2. Click on **Accessibility**
3. Select **Live Speech** from the left sidebar
4. Under the **Voice** dropdown, you can see and select from available voices like:
   - Moira (default in this script)
   - Samantha
   - Alex
   - And many others

![Mac Live Speech Settings](SettingsForLiveSpeechVoice.png)

### Changing the Voice in the Script

To use a different voice, edit line 19 in [play_sound.py](play_sound.py):

```python
# Change from:
engine.setProperty('voice', 'com.apple.speech.synthesis.voice.moira')

# To another voice, for example:
engine.setProperty('voice', 'com.apple.speech.synthesis.voice.samantha')
```

Common macOS voice identifiers:
- `com.apple.speech.synthesis.voice.moira`
- `com.apple.speech.synthesis.voice.samantha`
- `com.apple.speech.synthesis.voice.alex`
- `com.apple.speech.synthesis.voice.karen`

## Security

The `pyttsx3` library has been verified as secure with:
- No known CVE vulnerabilities (as of 2025)
- Clean security scans from Snyk and Cloudsmith
- Offline operation (no network requests)
- Uses native system TTS engines

## Troubleshooting

### Script doesn't speak
- Ensure your system volume is turned up
- Check that your speakers/headphones are connected
- Verify `pyttsx3` is installed: `pip list | grep pyttsx3`

### Import errors
- Make sure you've installed pyttsx3: `pip install pyttsx3`
- Try upgrading: `pip install --upgrade pyttsx3`

### Voice not available
- The voice identifier must match exactly what's available on your system
- Comment out line 19 to use the system default voice

## License

This project is provided as-is for educational and personal use.
