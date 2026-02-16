from groq import Groq
import os
from app.config import settings

# Initialize Groq client
# Ensure GROQ_API_KEY is set in .env or environment
client = None
if settings.GROQ_API_KEY:
    client = Groq(api_key=settings.GROQ_API_KEY)

async def handle_turn(payload: dict):
    user_message = payload.get("message", "")
    
    # Default response if Groq is not configured
    reply = "Groq API Key is missing. Please configure GROQ_API_KEY in backend/.env"
    
    if client:
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful customer support assistant. Answer the user's query clearly and concisely."
                    },
                    {
                        "role": "user",
                        "content": user_message,
                    }
                ],
                model="llama-3.3-70b-versatile",
            )
            reply = chat_completion.choices[0].message.content
        except Exception as e:
            reply = f"Error communicating with Groq API: {str(e)}"
    
    return {
        "reply": reply,
        "sources": [],
        "escalated": False
    }
