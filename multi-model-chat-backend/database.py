import os
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Database URL from environment variable
# Default to SQLite (no installation required) or PostgreSQL if DATABASE_URL is set
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./chatdb.db"  # SQLite by default - no installation needed!
)

# Create engine with SQLite-specific settings if using SQLite
connect_args = {}
if "sqlite" in DATABASE_URL:
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, connect_args=connect_args, echo=False)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


class ChatSession(Base):
    """Chat session model to store interactions"""
    __tablename__ = "chat_sessions"

    id = Column(Integer, primary_key=True, index=True)
    created_by = Column(String(255), nullable=False, index=True)  # User identifier
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    title = Column(String(500), nullable=True)  # Brief description/title
    prompt = Column(Text, nullable=False)  # Entire prompt
    output = Column(Text, nullable=False)  # LLM output
    model = Column(String(100), nullable=False)  # Model used

    def to_dict(self):
        """Convert model to dictionary"""
        return {
            "id": self.id,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "title": self.title,
            "prompt": self.prompt,
            "output": self.output,
            "model": self.model,
        }


def init_db():
    """Initialize database - create all tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

