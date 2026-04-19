Bangla RAG Assistant

Overview
- This project is a Bangla FAQ assistant using a RAG pipeline:
	Retrieve -> Context -> LLM -> Generated Answer.
- Retriever: FAISS + sentence-transformers over data/faq.json.
- Generator model: openai/gpt-oss-120b:free via OpenRouter.

Setup
1. Create and activate a virtual environment.
2. Install dependencies:
	 pip install -r requirements.txt
3. Set OpenRouter API key:
	 Copy .env.example to .env and set your key:
	 OPENROUTER_API_KEY="your_key_here"
	 (.env is gitignored)

Run Backend
- uvicorn app.main:app --reload

Run Frontend
- Open frontend/index.html in a browser.
- Frontend calls backend at http://127.0.0.1:8000 by default.

API
- POST /chat
	Body:
	{
		"query": "ডেটা সায়েন্স প্রজেক্ট কীভাবে তৈরি করবো?"
	}
- Only query is required; topic and difficulty are optional.

Requirements Coverage Summary
- This project supports 5 Bangla topics (শিক্ষা, স্বাস্থ্য, ভ্রমণ, প্রযুক্তি, খেলাধুলা) with at least 3 FAQs per topic and Bangla input/output handling.
- A simple web interface is used where users only type a query, and the response includes metadata such as topic and difficulty.
- Metadata filtering is implemented to narrow retrieval by topic/difficulty before generating the final response.
- The backend follows a basic RAG pipeline: Retrieve -> Context -> LLM -> Generated Answer, grounded on the FAQ dataset.
- If no relevant answer is found, a clear fallback response is returned.
