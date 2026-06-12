# Speech to Text Converter

## Project Overview
This project is a simple speech-to-text tool built using Python. It takes an audio recording as input and converts the spoken content into text using a pretrained speech recognition model.

## Technologies Used
- Python
- SpeechRecognition library
- Google Speech Recognition API

## Features
- Accepts an audio file path from the user
- Displays supported languages with number-based selection
- Converts speech from audio into text
- Saves the recognized text into a user-defined output file
- Uses `output.txt` as the default output file if no name is entered
- Handles invalid file paths
- Handles invalid language choices

## How It Works
1. The user enters the path of an audio file.
2. The program checks whether the audio file exists.
3. The program displays available languages with numbers.
4. The user selects a language by entering a number.
5. The program reads the audio file.
6. The audio is sent to a pretrained speech recognition system.
7. The recognized text is displayed in the terminal.
8. The user enters an output file name.
9. If no output file name is entered, the text is saved to `output.txt`.

## Supported Languages

| Language | Code |
|---|---|
| English | en-US |
| Telugu | te-IN |
| Hindi | hi-IN |
| Tamil | ta-IN |
| Kannada | kn-IN |

## Project Structure

```text
speech to text/
├── audio/
│   └── sample.wav
├── main.py
├── output.txt
├── README.md
└── requirements.txt

## How To Run
Create and activate a virtual environment:

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py



## Limitations
- Works best with clear speech recordings.
- Accuracy may reduce for songs, background music, noisy audio, or unclear pronunciation.
- Requires an internet connection because it uses Google Speech Recognition.
- The tool transcribes speech but does not translate it.
-Long audio files may not work well in the current version.

## Future Improvements
- Add support for more languages.
- Add support for MP3, AAC, and M4A audio formats.
- Add noise reduction before recognition.
- Support long audio files by splitting them into smaller parts.
- Build a simple web interface for easier use.
-Add translation support after transcription.


## Learning Outcomes

Through this project, I learned:
How a speech-to-text system works at a basic level
How audio recordings can be used as input in a Python program
How to use the SpeechRecognition library
How to use a pretrained speech recognition model instead of training a model from scratch
How language codes affect speech recognition accuracy
How to handle different languages such as English, Telugu, Hindi, Tamil, and Kannada
How to validate user input such as file paths and language choices
How to handle basic errors using try-except
How to save recognized text into an output file
How to use a default output file name when the user leaves input empty
Why clear speech gives better results than songs, noisy audio, or unclear pronunciation
How to create a virtual environment for a Python project
How to document a project using a README.md file