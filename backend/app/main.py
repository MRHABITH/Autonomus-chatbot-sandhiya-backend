from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.config import settings
from app.orchestrator import handle_turn

app = FastAPI(title="Autonomous Support Bot")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific frontend URL
    allow_credentials=False, # Must be False for wildcard origins in some browsers
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    session_id: str
    user_id: str
    message: str
    channel: str = "web"

@app.get("/")
async def root():
    return {"status": "ok", "message": "Autonomous Support Bot API is running"}

@app.post("/chat")
async def chat(req: ChatRequest):
    result = await handle_turn(req.dict())
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
