from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from app.rag import retrieve
from app.rag import build_context
from app.rag import has_relevant_context
from app.llm import generate_answer
from app.utils import filter_by_metadata, normalize_text
from app.config import FALLBACK_MESSAGE, NO_ANSWER_TOKEN

router = APIRouter()


class ChatRequest(BaseModel):
    query: str
    topic: Optional[str] = None
    difficulty: Optional[str] = None


def create_routes(index, data):

    @router.post("/chat")
    def chat(request: ChatRequest):
        query = normalize_text(request.query)

        results = retrieve(query, index, data)

        filtered = filter_by_metadata(
            results,
            topic=request.topic,
            difficulty=request.difficulty
        )

        if not filtered:
            return {
                "answer": FALLBACK_MESSAGE,
                "topic": None,
                "difficulty": None,
                "found": False,
            }

        if not has_relevant_context(filtered):
            return {
                "answer": FALLBACK_MESSAGE,
                "topic": None,
                "difficulty": None,
                "found": False,
            }

        context = build_context(filtered)

        try:
            answer = generate_answer(query, context)
        except Exception:
            answer = filtered[0]["answer"]

        if answer.strip().upper() == NO_ANSWER_TOKEN:
            return {
                "answer": FALLBACK_MESSAGE,
                "topic": None,
                "difficulty": None,
                "found": False,
            }

        return {
            "answer": answer,
            "source_question": filtered[0]["question"],
            "topic": filtered[0]["topic"],
            "difficulty": filtered[0]["difficulty"],
            "found": True,
        }

    return router