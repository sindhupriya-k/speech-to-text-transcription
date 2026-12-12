import os
import speech_recognition as sr


# Supported language codes for Google Speech Recognition
language_codes = {
    "English": "en-US",
    "Telugu": "te-IN",
    "Hindi": "hi-IN",
    "Tamil": "ta-IN",
    "Kannada": "kn-IN"
}


def convert_audio_to_text(audio_file_path, language_code):
    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(audio_file_path) as source:
            print("Reading audio file...")
            audio_data = recognizer.record(source)

        print("Converting speech to text...")
        text = recognizer.recognize_google(
            audio_data,
            language=language_code
        )
        return text

    except sr.UnknownValueError:
        print("Sorry, the speech was not clear enough to understand.")
        return None

    except sr.RequestError:
        print("Could not connect to the speech recognition service.")
        return None

def select_language():
    language_list = list(language_codes.items())

    print("\nAvailable Languages:")
    for index, (language_name, language_code) in enumerate(language_list, start=1):
        print(index, ".", language_name, "-", language_code)

    choice = input("\nChoose a language number: ")

    if not choice.isdigit():
        print("Invalid choice. Please enter a number.")
        return None

    choice = int(choice)

    if choice < 1 or choice > len(language_list):
        print("Invalid choice. Please choose a number from the list.")
        return None

    selected_language_name, selected_language_code = language_list[choice - 1]
    print("Selected language:", selected_language_name)

    return selected_language_code


def main():
    audio_path = input("Enter audio file path: ")

    if not os.path.exists(audio_path):
        print("Audio file not found. Please check the file path.")
        return

    language = select_language()
    if language is None:
        return

    result = convert_audio_to_text(audio_path, language)

    if result is None:
        return

    print("\nRecognized Text:")
    print(result)

    output_file = input("\nEnter output file name: ")

    if output_file == "":
        output_file = "output.txt"

    if os.path.abspath(output_file) == os.path.abspath(audio_path):
        print("Error: Output file cannot be the same as the input audio file.")
        return

    # UTF-8 keeps Indian language text readable in the output file
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(result)

    print("\nText saved to", output_file)

if __name__ == "__main__":
    main()