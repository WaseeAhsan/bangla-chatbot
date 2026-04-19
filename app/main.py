from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.embeddings import build_index
from app.routes import create_routes

app = FastAPI()   # 👈 THIS LINE MUST EXIST

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

index, data = build_index()

app.include_router(create_routes(index, data))


@app.get("/")
def root():
    return {"message": "API is running"}