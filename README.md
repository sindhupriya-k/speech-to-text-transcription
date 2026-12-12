# Speech-to-Text Transcription

## Project Overview

A Python-based speech-to-text application that converts spoken content from audio recordings into written text using the SpeechRecognition library and Google's pretrained speech recognition service.

The application supports multiple languages and allows users to save the recognized transcription to a text file.

## Problem Statement

Manually converting audio recordings into text can be time-consuming. This project provides a simple way to convert speech recordings into text using an existing speech recognition service.

## Technologies Used

- Python
- SpeechRecognition
- Google Speech Recognition API

## Features

- Accepts an audio file path from the user.
- Provides number-based language selection.
- Supports English, Telugu, Hindi, Tamil, and Kannada.
- Converts speech from audio recordings into text.
- Displays the recognized transcription in the terminal.
- Saves the transcription to a user-defined output file.
- Uses `output.txt` as the default output file.
- Handles invalid file paths and language selections.
- Handles common speech recognition errors.

## Supported Languages

| Language | Language Code |
| -------- | ------------- |
| English  | en-US         |
| Telugu   | te-IN         |
| Hindi    | hi-IN         |
| Tamil    | ta-IN         |
| Kannada  | kn-IN         |

## How It Works

1. The user provides the path to an audio file.
2. The application validates whether the file exists.
3. The user selects a language from the available options.
4. The application loads the audio recording.
5. The SpeechRecognition library processes the audio.
6. The audio is submitted to Google's speech recognition service.
7. The recognized text is displayed in the terminal.
8. The user provides an output filename.
9. The transcription is saved as a UTF-8 text file.

## Project Structure

```text
speech-to-text-transcription/
│
├── audio/
│   └── sample.wav
│
├── main.py
├── requirements.txt
├── README.md
└── output.txt
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/sindhupriya-k/speech-to-text-transcription.git
cd speech-to-text-transcription
```

### 2. Create a virtual environment

```bash
py -3.11 -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

Follow the terminal prompts to select the audio file, language, and output filename.

## Limitations

- Requires an internet connection to access Google's speech recognition service.
- Recognition accuracy depends on audio quality, pronunciation, and background noise.
- Songs and recordings with background music may produce less accurate results.
- The current implementation processes the audio recording as a whole.
- Very long audio recordings may not work reliably.
- The application transcribes speech but does not translate it into another language.

## Future Improvements

- Support additional audio formats such as MP3, AAC, and M4A.
- Split long recordings into smaller segments for processing.
- Apply noise reduction to improve recognition quality.
- Add a simple web interface.
- Introduce translation functionality after transcription.

## Learning Outcomes

Through this project, I learned:

- How a basic speech-to-text application works.
- How to use audio recordings as input in Python.
- How to integrate the SpeechRecognition library.
- How to use a pretrained speech recognition service instead of training a model from scratch.
- How language codes influence speech recognition.
- How to process speech in multiple languages.
- How to validate file paths and user inputs.
- How to handle errors using exception handling.
- How to save recognized text into UTF-8 files.
- How to create and manage Python virtual environments.

## Author

Developed as a Python project to explore speech recognition and multilingual audio transcription.
