from fastapi import FastAPI
from app.api.routes import ingest, chat, health

app = FastAPI(title="RAG Backend")

app.include_router(health.router)
app.include_router(ingest.router)
app.include_router(chat.router)
