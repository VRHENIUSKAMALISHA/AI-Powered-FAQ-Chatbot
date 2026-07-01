"""
==========================================================
AI FAQ CHATBOT
ADMIN ROUTES
admin.py
==========================================================
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime
from database import SessionLocal
from models import User
from passlib.context import CryptContext
# ==========================================================
# ROUTER
# ==========================================================

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

# ==========================================================
# MODELS
# ==========================================================

class DashboardStats(BaseModel):
    total_users: int
    total_faqs: int
    total_chats: int
    total_admins: int


class Activity(BaseModel):
    id: int
    action: str
    timestamp: str


# ==========================================================
# TEMP DATABASE
# ==========================================================

users = [
    {
        "id": 1,
        "name": "John",
        "email": "john@example.com",
        "role": "User"
    },
    {
        "id": 2,
        "name": "Sarah",
        "email": "sarah@example.com",
        "role": "Admin"
    }
]

faqs = [
    {
        "id": 1,
        "question": "How do I login?",
        "answer": "Use your email and password.",
        "category": "Authentication"
    }
]

chat_history = []

activities = []

# ==========================================================
# DASHBOARD
# ==========================================================

@router.get("/dashboard")
def dashboard():

    return {

        "total_users": len(users),

        "total_faqs": len(faqs),

        "total_chats": len(chat_history),

        "total_admins": len(
            [
                user
                for user in users
                if user["role"] == "Admin"
            ]
        ),

        "status": "Running"

    }

# ==========================================================
# SYSTEM STATISTICS
# ==========================================================

@router.get("/statistics")
def statistics():

    return {

        "users": len(users),

        "faqs": len(faqs),

        "chat_history": len(chat_history),

        "server_time": datetime.now(),

        "version": "1.0.0"

    }

# ==========================================================
# ACTIVITY LOG
# ==========================================================

@router.get("/activity")
def get_activity():

    return {

        "count": len(activities),

        "activities": activities

    }

# ==========================================================
# ADD ACTIVITY
# ==========================================================

@router.post("/activity")
def add_activity(activity: Activity):

    activities.append(activity.model_dump())

    return {

        "success": True,

        "message": "Activity Added"

    }

# ==========================================================
# RECENT USERS
# ==========================================================

@router.get("/recent-users")
def recent_users():

    return users[-5:]

# ==========================================================
# SERVER HEALTH
# ==========================================================

@router.get("/health")
def health():

    return {

        "status": "Healthy",

        "module": "Admin",

        "server": "Online"

    }

# ==========================================================
# COUNTS
# ==========================================================

@router.get("/counts")
def counts():

    return {

        "users": len(users),

        "faqs": len(faqs),

        "admins": len(
            [
                user
                for user in users
                if user["role"] == "Admin"
            ]
        ),

        "messages": len(chat_history)

    }

# ==========================================================
# END PART 1
# ==========================================================
"""
==========================================================
ADMIN.PY
PART 2
USER MANAGEMENT
==========================================================
"""

from fastapi import HTTPException
from pydantic import BaseModel
from typing import Optional

# ==========================================================
# USER MODEL
# ==========================================================


# ==========================================================
# GET ALL USERS
# ==========================================================

@router.get("/users")
def get_users():

    return {

        "success": True,

        "count": len(users),

        "users": users

    }


# ==========================================================
# GET USER BY ID
# ==========================================================

@router.get("/users/{user_id}")
def get_user(user_id: int):

    for user in users:

        if user["id"] == user_id:

            return {

                "success": True,

                "user": user

            }

    raise HTTPException(

        status_code=404,

        detail="User Not Found"

    )


# ==========================================================
# CREATE USER
# ==========================================================

@router.post("/users")
def create_user(user: User):

    for item in users:

        if item["email"] == user.email:

            raise HTTPException(

                status_code=400,

                detail="Email Already Exists"

            )

    users.append(user.model_dump())

    return {

        "success": True,

        "message": "User Created",

        "user": user

    }


# ==========================================================
# UPDATE USER
# ==========================================================

@router.put("/users/{user_id}")
def update_user(

    user_id: int,

    updated_user: User

):

    for index, user in enumerate(users):

        if user["id"] == user_id:

            users[index] = updated_user.model_dump()

            return {

                "success": True,

                "message": "User Updated",

                "user": updated_user

            }

    raise HTTPException(

        status_code=404,

        detail="User Not Found"

    )


# ==========================================================
# DELETE USER
# ==========================================================

@router.delete("/users/{user_id}")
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
# SEARCH USER
# ==========================================================

@router.get("/users/search/{keyword}")
def search_user(keyword: str):

    keyword = keyword.lower()

    results = []

    for user in users:

        if (

            keyword in user["name"].lower()

            or

            keyword in user["email"].lower()

            or

            keyword in user["role"].lower()

        ):

            results.append(user)

    return {

        "success": True,

        "count": len(results),

        "users": results

    }


# ==========================================================
# FILTER USERS
# ==========================================================

@router.get("/users/role/{role}")
def users_by_role(role: str):

    data = [

        user

        for user in users

        if user["role"].lower() == role.lower()

    ]

    return {

        "success": True,

        "count": len(data),

        "users": data

    }


# ==========================================================
# USER COUNT
# ==========================================================

@router.get("/users/count")
def user_count():

    return {

        "total_users": len(users)

    }


# ==========================================================
# LATEST USERS
# ==========================================================

@router.get("/users/latest")
def latest_users():

    return {

        "success": True,

        "users": users[-5:]

    }


# ==========================================================
# END PART 2
# ==========================================================
"""
==========================================================
ADMIN.PY
PART 3
FAQ MANAGEMENT
==========================================================
"""

from typing import List

# ==========================================================
# FAQ MODEL
# ==========================================================

class FAQModel(BaseModel):

    id: int

    question: str

    answer: str

    category: str


# ==========================================================
# GET ALL FAQS
# ==========================================================

@router.get("/faqs")
def get_all_faqs():

    return {

        "success": True,

        "count": len(faqs),

        "faqs": faqs

    }


# ==========================================================
# GET FAQ BY ID
# ==========================================================

@router.get("/faqs/{faq_id}")
def get_faq(faq_id: int):

    for faq in faqs:

        if faq["id"] == faq_id:

            return {

                "success": True,

                "faq": faq

            }

    raise HTTPException(

        status_code=404,

        detail="FAQ Not Found"

    )


# ==========================================================
# ADD FAQ
# ==========================================================

@router.post("/faqs")
def create_faq(faq: FAQModel):

    for item in faqs:

        if item["id"] == faq.id:

            raise HTTPException(

                status_code=400,

                detail="FAQ ID Already Exists"

            )

    faqs.append(faq.model_dump())

    return {

        "success": True,

        "message": "FAQ Created Successfully",

        "faq": faq

    }


# ==========================================================
# UPDATE FAQ
# ==========================================================

@router.put("/faqs/{faq_id}")
def update_faq(

    faq_id: int,

    updated_faq: FAQModel

):

    for index, faq in enumerate(faqs):

        if faq["id"] == faq_id:

            faqs[index] = updated_faq.model_dump()

            return {

                "success": True,

                "message": "FAQ Updated",

                "faq": updated_faq

            }

    raise HTTPException(

        status_code=404,

        detail="FAQ Not Found"

    )


# ==========================================================
# DELETE FAQ
# ==========================================================

@router.delete("/faqs/{faq_id}")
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
# SEARCH FAQ
# ==========================================================

@router.get("/faqs/search/{keyword}")
def search_faq(keyword: str):

    keyword = keyword.lower()

    results = []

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

        "success": True,

        "count": len(results),

        "faqs": results

    }


# ==========================================================
# FAQ CATEGORY
# ==========================================================

@router.get("/faqs/category/{category}")
def faq_category(category: str):

    data = [

        faq

        for faq in faqs

        if faq["category"].lower() == category.lower()

    ]

    return {

        "success": True,

        "count": len(data),

        "faqs": data

    }


# ==========================================================
# FAQ COUNT
# ==========================================================

@router.get("/faqs/count")
def faq_count():

    return {

        "total_faqs": len(faqs)

    }


# ==========================================================
# FAQ ANALYTICS
# ==========================================================

@router.get("/faqs/analytics")
def faq_analytics():

    categories = {}

    for faq in faqs:

        category = faq["category"]

        categories[category] = categories.get(category, 0) + 1

    return {

        "success": True,

        "total_faqs": len(faqs),

        "categories": categories

    }


# ==========================================================
# RECENT FAQS
# ==========================================================

@router.get("/faqs/latest")
def latest_faqs():

    return {

        "success": True,

        "faqs": faqs[-5:]

    }


# ==========================================================
# DUPLICATE CHECK
# ==========================================================

@router.get("/faqs/check/{question}")
def check_duplicate(question: str):

    for faq in faqs:

        if faq["question"].lower() == question.lower():

            return {

                "exists": True,

                "faq": faq

            }

    return {

        "exists": False

    }


# ==========================================================
# END PART 3
# ==========================================================
"""
==========================================================
ADMIN.PY
PART 4
SYSTEM MANAGEMENT
==========================================================
"""

from fastapi.responses import JSONResponse
from datetime import datetime

# ==========================================================
# SYSTEM LOGS
# ==========================================================

system_logs = []

# ==========================================================
# CHAT HISTORY
# ==========================================================

@router.get("/chat/history")
def get_chat_history():

    return {

        "success":True,

        "count":len(chat_history),

        "history":chat_history

    }

# ==========================================================
# CLEAR CHAT HISTORY
# ==========================================================

@router.delete("/chat/history")
def clear_chat_history():

    chat_history.clear()

    system_logs.append({

        "time":str(datetime.now()),

        "action":"Chat History Cleared"

    })

    return{

        "success":True,

        "message":"Chat History Deleted"

    }

# ==========================================================
# SYSTEM LOGS
# ==========================================================

@router.get("/logs")
def get_logs():

    return{

        "count":len(system_logs),

        "logs":system_logs

    }

# ==========================================================
# ADD LOG
# ==========================================================

@router.post("/logs")
def add_log(action:str):

    log={

        "time":str(datetime.now()),

        "action":action

    }

    system_logs.append(log)

    return{

        "success":True,

        "message":"Log Added"

    }

# ==========================================================
# DASHBOARD ANALYTICS
# ==========================================================

@router.get("/analytics")
def analytics():

    return{

        "users":len(users),

        "faqs":len(faqs),

        "messages":len(chat_history),

        "admins":len(

            [

                user

                for user in users

                if user["role"]=="Admin"

            ]

        ),

        "server":"Running"

    }

# ==========================================================
# EXPORT DATABASE
# ==========================================================

@router.get("/export")
def export_database():

    return{

        "users":users,

        "faqs":faqs,

        "chat_history":chat_history,

        "logs":system_logs

    }

# ==========================================================
# BACKUP DATABASE
# ==========================================================

@router.get("/backup")
def backup_database():

    backup={

        "backup_date":str(datetime.now()),

        "users":users,

        "faqs":faqs,

        "history":chat_history

    }

    return backup

# ==========================================================
# RESET SYSTEM
# ==========================================================

@router.post("/reset")
def reset_system():

    users.clear()

    faqs.clear()

    chat_history.clear()

    system_logs.clear()

    return{

        "success":True,

        "message":"System Reset Completed"

    }

# ==========================================================
# SERVER INFO
# ==========================================================

@router.get("/server")
def server_information():

    return{

        "name":"AI FAQ Chatbot",

        "version":"1.0.0",

        "framework":"FastAPI",

        "status":"Running"

    }

# ==========================================================
# GLOBAL EXCEPTION
# ==========================================================

@router.exception_handler(Exception)
async def global_exception_handler(request,exc):

    return JSONResponse(

        status_code=500,

        content={

            "success":False,

            "message":str(exc)

        }

    )

# ==========================================================
# STARTUP
# ==========================================================

@router.on_event("startup")
async def startup():

    print("="*50)

    print("ADMIN MODULE STARTED")

    print("="*50)

# ==========================================================
# SHUTDOWN
# ==========================================================

@router.on_event("shutdown")
async def shutdown():

    print("="*50)

    print("ADMIN MODULE STOPPED")

    print("="*50)

# ==========================================================
# END OF ADMIN.PY
# ==========================================================


pwd = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

