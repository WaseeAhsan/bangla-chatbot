import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "faq.json")
VECTOR_DB_PATH = os.path.join(BASE_DIR, "vectorstore")

MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_MODEL = "openai/gpt-oss-120b:free"
OPENROUTER_API_KEY = os.getenv(
	"OPENROUTER_API_KEY",
	"",
)

TOP_K = 5
MIN_SIMILARITY_SCORE = 0.42
NO_ANSWER_TOKEN = "NO_ANSWER"

FALLBACK_MESSAGE = "দুঃখিত, আমি এই প্রশ্নের উত্তর খুঁজে পাইনি।"