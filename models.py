"""
==========================================================
AI FAQ CHATBOT
DATABASE MODELS
models.py
==========================================================
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    Boolean,
    ForeignKey
)

from sqlalchemy.orm import relationship

from datetime import datetime

from database import Base

# ==========================================================
# USER TABLE
# ==========================================================

class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True
    )

    password = Column(
        String(255),
        nullable=False
    )

    role = Column(
        String(20),
        default="user"
    )

    is_active = Column(
        Boolean,
        default=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    chats = relationship(
        "ChatHistory",
        back_populates="user",
        cascade="all, delete"
    )

# ==========================================================
# FAQ TABLE
# ==========================================================

class FAQ(Base):

    __tablename__ = "faqs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    question = Column(
        Text,
        nullable=False
    )

    answer = Column(
        Text,
        nullable=False
    )

    category = Column(
        String(100),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

# ==========================================================
# CHAT HISTORY TABLE
# ==========================================================

class ChatHistory(Base):

    __tablename__ = "chat_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    question = Column(
        Text,
        nullable=False
    )

    answer = Column(
        Text,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    user = relationship(
        "User",
        back_populates="chats"
    )

# ==========================================================
# ADMIN LOG TABLE
# ==========================================================

class AdminLog(Base):

    __tablename__ = "admin_logs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    action = Column(
        String(255),
        nullable=False
    )

    description = Column(
        Text
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

# ==========================================================
# FEEDBACK TABLE
# ==========================================================

class Feedback(Base):

    __tablename__ = "feedback"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_name = Column(
        String(100)
    )

    message = Column(
        Text,
        nullable=False
    )

    rating = Column(
        Integer,
        default=5
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

# ==========================================================
# SYSTEM SETTINGS
# ==========================================================

class Settings(Base):

    __tablename__ = "settings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    site_name = Column(
        String(100),
        default="AI FAQ Chatbot"
    )

    theme = Column(
        String(20),
        default="light"
    )

    ai_model = Column(
        String(50),
        default="gemini"
    )

    maintenance = Column(
        Boolean,
        default=False
    )

# ==========================================================
# END OF FILE
# ==========================================================