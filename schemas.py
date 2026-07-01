"""
==========================================================
AI FAQ CHATBOT
SCHEMAS
schemas.py
==========================================================
"""

from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional
from datetime import datetime

# ==========================================================
# USER SCHEMAS
# ==========================================================

class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    role: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# CHANGE PASSWORD
# ==========================================================

class ChangePassword(BaseModel):
    old_password: str
    new_password: str


# ==========================================================
# JWT TOKEN
# ==========================================================

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


# ==========================================================
# FAQ SCHEMAS
# ==========================================================

class FAQBase(BaseModel):
    question: str
    answer: str
    category: str


class FAQCreate(FAQBase):
    pass


class FAQUpdate(FAQBase):
    pass


class FAQResponse(FAQBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# CHAT SCHEMAS
# ==========================================================

class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


class ChatHistoryCreate(BaseModel):
    user_id: int
    question: str
    answer: str


class ChatHistoryResponse(ChatHistoryCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# ADMIN LOG SCHEMAS
# ==========================================================

class AdminLogCreate(BaseModel):
    action: str
    description: Optional[str] = None


class AdminLogResponse(AdminLogCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# FEEDBACK SCHEMAS
# ==========================================================

class FeedbackCreate(BaseModel):
    user_name: str
    message: str
    rating: int


class FeedbackResponse(FeedbackCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# SETTINGS SCHEMAS
# ==========================================================

class SettingsUpdate(BaseModel):
    site_name: str
    theme: str
    ai_model: str
    maintenance: bool


class SettingsResponse(SettingsUpdate):
    id: int

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# COMMON RESPONSES
# ==========================================================

class SuccessResponse(BaseModel):
    success: bool
    message: str


class ErrorResponse(BaseModel):
    success: bool
    message: str


# ==========================================================
# DASHBOARD SCHEMA
# ==========================================================

class DashboardStats(BaseModel):
    total_users: int
    total_faqs: int
    total_chats: int
    total_admins: int


# ==========================================================
# SYSTEM STATUS
# ==========================================================

class SystemStatus(BaseModel):
    status: str
    version: str
    database: str


# ==========================================================
# END OF FILE
# ==========================================================