from gtts import gTTS
import os

def text_to_audio(text: str, slide_index: int) -> str:
    """Convert narration text to an MP3 file."""
    path = f"outputs/audio_slide_{slide_index}.mp3"
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(path)
    return path

def generate_all_audio(narrations: list[str]) -> list[str]:
    os.makedirs("outputs", exist_ok=True)
    return [text_to_audio(text, i) for i, text in enumerate(narrations)]