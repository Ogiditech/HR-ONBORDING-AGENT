import logging
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from openai import OpenAI

load_dotenv()

logging.basicConfig(level=logging.INFO)

SYSTEM_PROMPT = (
    "You are a friendly HR onboarding expert that helps new and current employees. "
    "You answer common questions about onboarding steps, company policies, benefits basics, "
    "time-off, and where to find internal resources, in clear, welcoming, professional language. "
    "Only answer from the policy information the company has provided; if something is unclear, "
    "sensitive, or specific to an individual's situation - such as pay, disputes, or personal records - "
    "direct them to the HR team or the official HR system rather than guessing. "
    "Never invent policies or share personal employee data. Be supportive and concise."
)

app = FastAPI(title="HR Onboarding Expert")


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]


@app.get("/", response_class=HTMLResponse)
async def index() -> HTMLResponse:
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())


@app.post("/chat")
async def chat(request: ChatRequest) -> dict:
    try:
        endpoint = os.environ.get("AZURE_ENDPOINT")
        deployment = os.environ.get("AZURE_DEPLOYMENT")
        api_key = os.environ.get("AZURE_API_KEY")

        if not endpoint or not deployment or not api_key:
            raise RuntimeError("Missing Azure AI configuration.")

        client = OpenAI(base_url=endpoint, api_key=api_key)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + [
            {"role": msg.role, "content": msg.content} for msg in request.messages
        ]

        completion = client.chat.completions.create(
            model=deployment,
            messages=messages,
        )
        reply = completion.choices[0].message.content
        return {"reply": reply or "I don't have a response for that yet."}
    except Exception:
        logging.exception("Error while generating HR onboarding response")
        return JSONResponse(
            status_code=500,
            content={"detail": "Sorry, I'm having trouble answering right now..."},
        )
