import sys
from pathlib import Path

# Add parent directory to path to allow imports from models
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from datetime import datetime

# Load environment variables
load_dotenv()

# Import model handlers
from models.openai_handler import handle_openai
from models.anthropic_handler import handle_anthropic
from models.google_handler import handle_google
from models.groq_handler import handle_groq

# Import database
from database import init_db, get_db, ChatSession

# Initialize database on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_db()
    yield
    # Shutdown (if needed)

app = FastAPI(title="Multi-Model Chat API", version="1.0.0", lifespan=lifespan)

# CORS Configuration
# For quick testing, allow all origins. For production, set CORS_ORIGINS in .env
cors_origins_env = os.getenv("CORS_ORIGINS", "*")
if cors_origins_env == "*":
    # Allow all origins for quick testing (disable credentials for wildcard)
    allow_origins = ["*"]
    allow_creds = False
else:
    allow_origins = cors_origins_env.split(",")
    allow_creds = True

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=allow_creds,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    model: str
    conversationHistory: Optional[List[Message]] = []
    user_id: Optional[str] = "anonymous"  # User identifier
    title: Optional[str] = None  # Optional title for the session

class ChatResponse(BaseModel):
    content: str
    model: str
    usage: Optional[dict] = None

# Health Check
@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Multi-Model Chat API is running"
    }

def generate_title_from_prompt(prompt: str, max_length: int = 100) -> str:
    """Generate a title from the prompt (first few words or truncated prompt)"""
    if not prompt:
        return "Untitled Chat"
    
    # Take first sentence or first 100 characters
    title = prompt.strip()
    if len(title) > max_length:
        title = title[:max_length].rsplit(' ', 1)[0] + "..."
    
    # Remove newlines and extra spaces
    title = ' '.join(title.split())
    return title


# Chat Endpoint
@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        # Route to appropriate model handler
        if request.model.startswith("gpt-") or request.model.startswith("o3-") or request.model.startswith("o4-"):
            response = await handle_openai(
                request.message, 
                request.model, 
                request.conversationHistory
            )
        elif request.model.startswith("claude-"):
            response = await handle_anthropic(
                request.message, 
                request.model, 
                request.conversationHistory
            )
        elif request.model.startswith("gemini-"):
            response = await handle_google(
                request.message, 
                request.model, 
                request.conversationHistory
            )
        elif request.model.startswith("groq-"):
            response = await handle_groq(
                request.message, 
                request.model, 
                request.conversationHistory
            )
        else:
            raise HTTPException(status_code=400, detail="Invalid model selected")
        
        # Save to database
        title = request.title or generate_title_from_prompt(request.message)
        
        # Response is a dict, so access with bracket notation
        chat_session = ChatSession(
            created_by=request.user_id,
            title=title,
            prompt=request.message,
            output=response["content"],
            model=request.model
        )
        
        db.add(chat_session)
        db.commit()
        db.refresh(chat_session)
        
        return response
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Get Available Models
@app.get("/api/models")
async def get_models():
    return {
        "categories": [
            {
                "category": "OpenAI GPT",
                "models": [
                    {"id": "o3-deep-research", "name": "O3 Deep Research", "description": "Deep research model"},
                    {"id": "o4-mini-deep-research", "name": "O4 Mini Deep Research", "description": "Mini deep research model"},
                    {"id": "gpt-4o", "name": "GPT-4o", "description": "Most capable model"},
                    {"id": "gpt-5", "name": "GPT-5", "description": "Advanced model"},
                    {"id": "gpt-5.1", "name": "GPT-5.1", "description": "Latest GPT-5 version"},
                ]
            },
            {
                "category": "Google Gemini",
                "models": [
                    {"id": "gemini-3-pro-preview", "name": "Gemini 3 Pro (Preview)", "description": "Most capable model"},
                    {"id": "gemini-2.5-pro", "name": "Gemini 2.5 Pro", "description": "Advanced reasoning"},
                    {"id": "gemini-2.5-flash", "name": "Gemini 2.5 Flash", "description": "Fast and efficient"},
                    {"id": "gemini-2.5-flash-lite", "name": "Gemini 2.5 Flash Lite", "description": "Lightweight and fast"},
                    {"id": "gemini-2.0-flash", "name": "Gemini 2.0 Flash", "description": "Previous generation flash model"},
                ]
            },
            {
                "category": "Anthropic Claude",
                "models": [
                    {"id": "claude-3-opus", "name": "Claude 3 Opus", "description": "Most capable"},
                    {"id": "claude-3-sonnet", "name": "Claude 3 Sonnet", "description": "Balanced"},
                    {"id": "claude-3-haiku", "name": "Claude 3 Haiku", "description": "Fastest"},
                ]
            },
            {
                "category": "Groq (Fast)",
                "models": [
                    {"id": "groq-qwen3-32b", "name": "Qwen3 32B", "description": "Qwen 3 32B model"},
                    {"id": "groq-llama3-70b", "name": "Llama 3.3 70B Versatile", "description": "Large versatile model"},
                    {"id": "groq-kimi-k2", "name": "Kimi K2 Instruct", "description": "Moonshot AI Kimi K2"},
                    {"id": "groq-gpt-oss-120b", "name": "GPT-OSS 120B", "description": "OpenAI GPT-OSS 120B"},
                ]
            }
        ]
    }

# Session Management Endpoints

class SessionResponse(BaseModel):
    id: int
    created_by: str
    created_at: str
    updated_at: str
    title: Optional[str]
    prompt: str
    output: str
    model: str

class SessionListResponse(BaseModel):
    sessions: List[SessionResponse]
    total: int

# Get all sessions
@app.get("/api/sessions", response_model=SessionListResponse)
async def get_sessions(
    user_id: Optional[str] = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get all chat sessions, optionally filtered by user_id"""
    query = db.query(ChatSession)
    
    if user_id:
        query = query.filter(ChatSession.created_by == user_id)
    
    total = query.count()
    sessions = query.order_by(ChatSession.created_at.desc()).offset(skip).limit(limit).all()
    
    return SessionListResponse(
        sessions=[SessionResponse(**session.to_dict()) for session in sessions],
        total=total
    )

# Get session by ID
@app.get("/api/sessions/{session_id}", response_model=SessionResponse)
async def get_session(session_id: int, db: Session = Depends(get_db)):
    """Get a specific chat session by ID"""
    session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return SessionResponse(**session.to_dict())

# Update session title
class UpdateTitleRequest(BaseModel):
    title: str

@app.patch("/api/sessions/{session_id}/title")
async def update_session_title(
    session_id: int,
    request: UpdateTitleRequest,
    db: Session = Depends(get_db)
):
    """Update the title of a chat session"""
    session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session.title = request.title
    session.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(session)
    
    return SessionResponse(**session.to_dict())

# Delete session
@app.delete("/api/sessions/{session_id}")
async def delete_session(session_id: int, db: Session = Depends(get_db)):
    """Delete a chat session"""
    session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    db.delete(session)
    db.commit()
    
    return {"message": "Session deleted successfully", "id": session_id}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))