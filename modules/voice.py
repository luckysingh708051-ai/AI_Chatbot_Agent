import tempfile
from pydub import AudioSegment
import speech_recognition as sr


def speech_to_text(audio):

    try:

        # Save recorded WebM
        with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as f:
            f.write(audio["bytes"])
            webm_path = f.name

        # Convert to WAV
        wav_path = webm_path.replace(".webm", ".wav")

        sound = AudioSegment.from_file(webm_path)
        sound.export(wav_path, format="wav")

        recognizer = sr.Recognizer()

        with sr.AudioFile(wav_path) as source:
            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data)

        return text

    except Exception as e:
        print("Speech Error:", e)
        return ""