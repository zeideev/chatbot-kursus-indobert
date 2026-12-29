from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .pipeline.bot import ChatBot

app = FastAPI(title="Chatbot Kursus IndoBERT")
bot = ChatBot()


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=64)
    message: str = Field(min_length=1, max_length=500)


@app.post("/chat")
def chat(req: ChatRequest):
    return bot.reply(req.session_id, req.message)


static = Path(__file__).resolve().parent.parent / "static"
app.mount("/", StaticFiles(directory=static, html=True), name="static")
