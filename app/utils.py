import json
from app.config import DATA_PATH
from gtts import gTTS


def load_faq_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_text(text: str) -> str:
    """
    Basic normalization for Bangla + English queries
    """
    return text.strip().lower()


def filter_by_metadata(results, topic=None, difficulty=None):
    filtered = []

    for item in results:
        if topic and item["topic"] != topic:
            continue
        if difficulty and item["difficulty"] != difficulty:
            continue
        filtered.append(item)

    return filtered

def text_to_speech(text, filename="output.mp3"):
    tts = gTTS(text=text, lang='bn')
    tts.save(filename)
    return filename