"""
==========================================================
AI FAQ CHATBOT
FastAPI Backend
app.py
==========================================================
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import uvicorn

# ==========================================================
# FASTAPI APP
# ==========================================================

app = FastAPI(
    title="AI FAQ Chatbot API",
    description="Backend API for AI Powered FAQ Chatbot",
    version="1.0.0"
)

# ==========================================================
# CORS
# ==========================================================

origins = [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Change later for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================================
# MODELS
# ==========================================================

class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


class ChatRequest(BaseModel):
    message: str


class FAQ(BaseModel):
    id: int
    question: str
    answer: str
    category: str


# ==========================================================
# TEMP DATABASE
# ==========================================================

users = []

faqs = [

    {
        "id":1,
        "question":"How do I login?",
        "answer":"Use your registered email and password.",
        "category":"Authentication"
    },

    {
        "id":2,
        "question":"How to reset password?",
        "answer":"Click Forgot Password.",
        "category":"Account"
    }

]

# ==========================================================
# ROOT
# ==========================================================

@app.get("/")
def root():

    return {

        "message":"AI FAQ Chatbot API Running",

        "version":"1.0.0"

    }

# ==========================================================
# HEALTH
# ==========================================================

@app.get("/health")
def health():

    return {

        "status":"Healthy",

        "server":"Running"

    }

# ==========================================================
# LOGIN
# ==========================================================

@app.post("/login")
def login(data: LoginRequest):

    for user in users:

        if (

            user["email"] == data.email

            and

            user["password"] == data.password

        ):

            return {

                "success":True,

                "token":"demo-token",

                "role":"user",

                "user":user

            }

    raise HTTPException(

        status_code=401,

        detail="Invalid Email or Password"

    )

# ==========================================================
# REGISTER
# ==========================================================

@app.post("/register")
def register(data: RegisterRequest):

    for user in users:

        if user["email"] == data.email:

            raise HTTPException(

                status_code=400,

                detail="Email already exists"

            )

    user = {

        "id":len(users)+1,

        "name":data.name,

        "email":data.email,

        "password":data.password,

        "role":"user"

    }

    users.append(user)

    return {

        "success":True,

        "message":"Registration Successful",

        "user":user

    }

# ==========================================================
# GET USERS
# ==========================================================

@app.get("/users")
def get_users():

    return users

# ==========================================================
# RUN SERVER
# ==========================================================

if __name__ == "__main__":

    uvicorn.run(

        "app:app",

        host="127.0.0.1",

        port=8000,

        reload=True

    )
    # ==========================================================
# CHAT ENDPOINT
# ==========================================================

@app.post("/chat")
def chat(request: ChatRequest):

    question = request.message.lower()

    for faq in faqs:

        if faq["question"].lower() in question:

            return {

                "reply": faq["answer"]

            }

    return {

        "reply": (
            "Sorry, I couldn't find an answer in the FAQ database. "
            "This is where Gemini/OpenAI integration will respond."
        )

    }


# ==========================================================
# GET FAQS
# ==========================================================

@app.get("/faqs")
def get_faqs():

    return {

        "count": len(faqs),

        "faqs": faqs

    }


# ==========================================================
# ADD FAQ
# ==========================================================

@app.post("/faqs")
def add_faq(faq: FAQ):

    for item in faqs:

        if item["id"] == faq.id:

            raise HTTPException(

                status_code=400,

                detail="FAQ ID already exists"

            )

    new_faq = faq.model_dump()

    faqs.append(new_faq)

    return {

        "success": True,

        "message": "FAQ Added Successfully",

        "faq": new_faq

    }


# ==========================================================
# UPDATE FAQ
# ==========================================================

@app.put("/faqs/{faq_id}")
def update_faq(

    faq_id: int,

    updated_faq: FAQ

):

    for index, faq in enumerate(faqs):

        if faq["id"] == faq_id:

            faqs[index] = updated_faq.model_dump()

            return {

                "success": True,

                "message": "FAQ Updated",

                "faq": faqs[index]

            }

    raise HTTPException(

        status_code=404,

        detail="FAQ Not Found"

    )


# ==========================================================
# DELETE FAQ
# ==========================================================

@app.delete("/faqs/{faq_id}")
def delete_faq(faq_id: int):

    for faq in faqs:

        if faq["id"] == faq_id:

            faqs.remove(faq)

            return {

                "success": True,

                "message": "FAQ Deleted"

            }

    raise HTTPException(

        status_code=404,

        detail="FAQ Not Found"

    )


# ==========================================================
# FAQ SEARCH
# ==========================================================

@app.get("/faqs/search/{keyword}")
def search_faq(keyword: str):

    results = []

    keyword = keyword.lower()

    for faq in faqs:

        if (

            keyword in faq["question"].lower()

            or

            keyword in faq["answer"].lower()

            or

            keyword in faq["category"].lower()

        ):

            results.append(faq)

    return {

        "count": len(results),

        "results": results

    }


# ==========================================================
# FAQ COUNT
# ==========================================================

@app.get("/faqs/count")
def faq_count():

    return {

        "total_faqs": len(faqs)

    }


# ==========================================================
# USERS COUNT
# ==========================================================

@app.get("/users/count")
def users_count():

    return {

        "total_users": len(users)

    } 
    # ==========================================================
# CHAT HISTORY
# ==========================================================

chat_history = []


class ChatHistory(BaseModel):
    user: str
    question: str
    answer: str


@app.get("/chat/history")
def get_chat_history():

    return {

        "count": len(chat_history),

        "history": chat_history

    }


@app.post("/chat/history")
def save_chat(chat: ChatHistory):

    chat_history.append(chat.model_dump())

    return {

        "success": True,

        "message": "Chat Saved"

    }


@app.delete("/chat/history")
def clear_chat_history():

    chat_history.clear()

    return {

        "success": True,

        "message": "Chat History Cleared"

    }


# ==========================================================
# ADMIN DASHBOARD
# ==========================================================

@app.get("/admin/dashboard")
def dashboard():

    return {

        "total_users": len(users),

        "total_faqs": len(faqs),

        "total_chats": len(chat_history),

        "server_status": "Running"

    }


# ==========================================================
# SYSTEM STATISTICS
# ==========================================================

@app.get("/statistics")
def statistics():

    return {

        "users": len(users),

        "faqs": len(faqs),

        "chat_history": len(chat_history),

        "uptime": "Running",

        "version": "1.0.0"

    }


# ==========================================================
# RECENT ACTIVITY
# ==========================================================

activity_log = []


@app.post("/activity")
def add_activity(message: str):

    activity_log.append(message)

    return {

        "success": True

    }


@app.get("/activity")
def get_activity():

    return {

        "count": len(activity_log),

        "activities": activity_log

    }


# ==========================================================
# DELETE USER
# ==========================================================

@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return {

                "success": True,

                "message": "User Deleted"

            }

    raise HTTPException(

        status_code=404,

        detail="User Not Found"

    )


# ==========================================================
# UPDATE USER
# ==========================================================

@app.put("/users/{user_id}")
def update_user(

    user_id: int,

    data: RegisterRequest

):

    for user in users:

        if user["id"] == user_id:

            user["name"] = data.name

            user["email"] = data.email

            user["password"] = data.password

            return {

                "success": True,

                "user": user

            }

    raise HTTPException(

        status_code=404,

        detail="User Not Found"

    )


# ==========================================================
# GLOBAL EXCEPTION
# ==========================================================

@app.exception_handler(Exception)

async def global_exception(

    request,

    exc

):

    return {

        "success": False,

        "message": str(exc)

    }


# ==========================================================
# STARTUP
# ==========================================================

@app.on_event("startup")

async def startup():

    print("=" * 50)

    print("AI FAQ CHATBOT BACKEND STARTED")

    print("Server : http://127.0.0.1:8000")

    print("=" * 50)


# ==========================================================
# SHUTDOWN
# ==========================================================

@app.on_event("shutdown")

async def shutdown():

    print("Server Stopped")


# ==========================================================
# END OF APP.PY PART 2B
# ==========================================================
