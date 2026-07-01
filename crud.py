"""
==========================================================
AI FAQ CHATBOT
CRUD OPERATIONS
PART 1 - USER CRUD
==========================================================
"""

from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate
from sqlalchemy import or_


# ==========================================================
# CREATE USER
# ==========================================================

def create_user(db: Session, user: UserCreate, hashed_password: str):

    db_user = User(
        name=user.name,
        email=user.email,
        password=hashed_password,
        role="user"
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
def search_faq(
    db: Session,
    keyword: str
):

    keyword = f"%{keyword}%"

    return (
        db.query(FAQ)
        .filter(
            or_(
                FAQ.question.ilike(keyword),
                FAQ.answer.ilike(keyword),
                FAQ.category.ilike(keyword)
            )
        )
        .all()
    )
# ==========================================================
# GET USER BY ID
# ==========================================================

def get_user_by_id(db: Session, user_id: int):

    return (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

# ==========================================================
# GET USER BY EMAIL
# ==========================================================

def get_user_by_email(db: Session, email: str):

    return (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

# ==========================================================
# GET ALL USERS
# ==========================================================

def get_all_users(
    db: Session,
    skip: int = 0,
    limit: int = 100
):

    return (
        db.query(User)
        .offset(skip)
        .limit(limit)
        .all()
    )

# ==========================================================
# UPDATE USER
# ==========================================================

def update_user(

    db: Session,

    user_id: int,

    name: str,

    email: str

):

    user = get_user_by_id(db, user_id)

    if not user:

        return None

    user.name = name
    user.email = email

    db.commit()

    db.refresh(user)

    return user

# ==========================================================
# CHANGE USER ROLE
# ==========================================================

def change_user_role(

    db: Session,

    user_id: int,

    role: str

):

    user = get_user_by_id(db, user_id)

    if not user:

        return None

    user.role = role

    db.commit()

    db.refresh(user)

    return user

# ==========================================================
# CHANGE PASSWORD
# ==========================================================

def update_password(

    db: Session,

    user_id: int,

    hashed_password: str

):

    user = get_user_by_id(db, user_id)

    if not user:

        return None

    user.password = hashed_password

    db.commit()

    db.refresh(user)

    return user

# ==========================================================
# ACTIVATE USER
# ==========================================================

def activate_user(

    db: Session,

    user_id: int

):

    user = get_user_by_id(db, user_id)

    if not user:

        return None

    user.is_active = True

    db.commit()

    db.refresh(user)

    return user

# ==========================================================
# DEACTIVATE USER
# ==========================================================

def deactivate_user(

    db: Session,

    user_id: int

):

    user = get_user_by_id(db, user_id)

    if not user:

        return None

    user.is_active = False

    db.commit()

    db.refresh(user)

    return user

# ==========================================================
# DELETE USER
# ==========================================================

def delete_user(

    db: Session,

    user_id: int

):

    user = get_user_by_id(db, user_id)

    if not user:

        return False

    db.delete(user)

    db.commit()

    return True

# ==========================================================
# SEARCH USERS
# ==========================================================

def search_users(

    db: Session,

    keyword: str

):

  def search_users(
    db: Session,
    keyword: str
):

    keyword = f"%{keyword}%"

    return (
        db.query(User)
        .filter(
            or_(
                User.name.ilike(keyword),
                User.email.ilike(keyword)
            )
        )
        .all()
    )
# ==========================================================
# USER COUNT
# ==========================================================

def user_count(db: Session):

    return db.query(User).count()

# ==========================================================
# ADMIN COUNT
# ==========================================================

def admin_count(db: Session):

    return (

        db.query(User)

        .filter(

            User.role == "admin"

        )

        .count()

    )

# ==========================================================
# ACTIVE USERS
# ==========================================================

def active_users(db: Session):

    return (

        db.query(User)

        .filter(

            User.is_active == True

        )

        .all()

    )

# ==========================================================
# END PART 1
# ==========================================================
"""
==========================================================
AI FAQ CHATBOT
CRUD OPERATIONS
PART 2 - FAQ CRUD
==========================================================
"""

from sqlalchemy.orm import Session
from sqlalchemy import func
from models import FAQ
from schemas import FAQCreate

# ==========================================================
# CREATE FAQ
# ==========================================================

def create_faq(db: Session, faq: FAQCreate):

    db_faq = FAQ(
        question=faq.question,
        answer=faq.answer,
        category=faq.category
    )

    db.add(db_faq)
    db.commit()
    db.refresh(db_faq)

    return db_faq


# ==========================================================
# GET FAQ BY ID
# ==========================================================

def get_faq_by_id(db: Session, faq_id: int):

    return (
        db.query(FAQ)
        .filter(FAQ.id == faq_id)
        .first()
    )


# ==========================================================
# GET ALL FAQS
# ==========================================================

def get_all_faqs(
    db: Session,
    skip: int = 0,
    limit: int = 100
):

    return (
        db.query(FAQ)
        .offset(skip)
        .limit(limit)
        .all()
    )


# ==========================================================
# UPDATE FAQ
# ==========================================================

def update_faq(

    db: Session,

    faq_id: int,

    question: str,

    answer: str,

    category: str

):

    faq = get_faq_by_id(db, faq_id)

    if faq is None:

        return None

    faq.question = question
    faq.answer = answer
    faq.category = category

    db.commit()
    db.refresh(faq)

    return faq


# ==========================================================
# DELETE FAQ
# ==========================================================

def delete_faq(

    db: Session,

    faq_id: int

):

    faq = get_faq_by_id(db, faq_id)

    if faq is None:

        return False

    db.delete(faq)

    db.commit()

    return True


# ==========================================================
# SEARCH FAQ
# ==========================================================

def search_faq(

    db: Session,

    keyword: str

):

    keyword = f"%{keyword}%"

    return (

        db.query(FAQ)

        .filter(

            FAQ.question.ilike(keyword)

            |

            FAQ.answer.ilike(keyword)

            |

            FAQ.category.ilike(keyword)

        )

        .all()

    )


# ==========================================================
# FAQ BY CATEGORY
# ==========================================================

def get_faq_by_category(

    db: Session,

    category: str

):

    return (

        db.query(FAQ)

        .filter(

            FAQ.category == category

        )

        .all()

    )


# ==========================================================
# GET ALL CATEGORIES
# ==========================================================

def get_categories(db: Session):

    rows = (

        db.query(

            FAQ.category

        )

        .distinct()

        .all()

    )

    return [

        row[0]

        for row in rows

    ]


# ==========================================================
# FAQ COUNT
# ==========================================================

def faq_count(db: Session):

    return db.query(FAQ).count()


# ==========================================================
# CATEGORY COUNT
# ==========================================================

def category_statistics(db: Session):

    rows = (

        db.query(

            FAQ.category,

            func.count(FAQ.id)

        )

        .group_by(

            FAQ.category

        )

        .all()

    )

    result = []

    for category, total in rows:

        result.append({

            "category": category,

            "total": total

        })

    return result


# ==========================================================
# RECENT FAQS
# ==========================================================

def recent_faqs(

    db: Session,

    limit: int = 5

):

    return (

        db.query(FAQ)

        .order_by(

            FAQ.created_at.desc()

        )

        .limit(limit)

        .all()

    )


# ==========================================================
# CHECK DUPLICATE FAQ
# ==========================================================

def faq_exists(

    db: Session,

    question: str

):

    return (

        db.query(FAQ)

        .filter(

            FAQ.question == question

        )

        .first()

    )


# ==========================================================
# DELETE ALL FAQS
# ==========================================================

def delete_all_faqs(db: Session):

    deleted = db.query(FAQ).delete()

    db.commit()

    return deleted


# ==========================================================
# END PART 2
# ==========================================================
"""
==========================================================
AI FAQ CHATBOT
CRUD OPERATIONS
PART 3
==========================================================
"""

from sqlalchemy.orm import Session
from models import ChatHistory, AdminLog, Feedback, Settings, User, FAQ

# ==========================================================
# CHAT HISTORY
# ==========================================================

def create_chat(
    db: Session,
    user_id: int,
    question: str,
    answer: str
):

    chat = ChatHistory(
        user_id=user_id,
        question=question,
        answer=answer
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)

    return chat


def get_chat_history(
    db: Session,
    user_id: int
):

    return (
        db.query(ChatHistory)
        .filter(ChatHistory.user_id == user_id)
        .order_by(ChatHistory.created_at.desc())
        .all()
    )


def delete_chat(
    db: Session,
    chat_id: int
):

    chat = (
        db.query(ChatHistory)
        .filter(ChatHistory.id == chat_id)
        .first()
    )

    if not chat:
        return False

    db.delete(chat)
    db.commit()

    return True


def clear_user_chat(
    db: Session,
    user_id: int
):

    deleted = (
        db.query(ChatHistory)
        .filter(ChatHistory.user_id == user_id)
        .delete()
    )

    db.commit()

    return deleted

# ==========================================================
# ADMIN LOGS
# ==========================================================

def create_log(
    db: Session,
    action: str,
    description: str
):

    log = AdminLog(
        action=action,
        description=description
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log


def get_logs(db: Session):

    return (
        db.query(AdminLog)
        .order_by(AdminLog.created_at.desc())
        .all()
    )

# ==========================================================
# FEEDBACK
# ==========================================================

def create_feedback(
    db: Session,
    user_name: str,
    message: str,
    rating: int
):

    feedback = Feedback(
        user_name=user_name,
        message=message,
        rating=rating
    )

    db.add(feedback)
    db.commit()
    db.refresh(feedback)

    return feedback


def get_feedback(db: Session):

    return (
        db.query(Feedback)
        .order_by(Feedback.created_at.desc())
        .all()
    )


def delete_feedback(
    db: Session,
    feedback_id: int
):

    feedback = (
        db.query(Feedback)
        .filter(Feedback.id == feedback_id)
        .first()
    )

    if not feedback:
        return False

    db.delete(feedback)
    db.commit()

    return True

# ==========================================================
# SETTINGS
# ==========================================================

def get_settings(db: Session):

    settings = (
        db.query(Settings)
        .first()
    )

    if settings is None:

        settings = Settings()

        db.add(settings)

        db.commit()

        db.refresh(settings)

    return settings


def update_settings(
    db: Session,
    site_name: str,
    theme: str,
    ai_model: str,
    maintenance: bool
):

    settings = get_settings(db)

    settings.site_name = site_name
    settings.theme = theme
    settings.ai_model = ai_model
    settings.maintenance = maintenance

    db.commit()
    db.refresh(settings)

    return settings

# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard_statistics(db: Session):

    return {

        "total_users":
        db.query(User).count(),

        "total_faqs":
        db.query(FAQ).count(),

        "total_chats":
        db.query(ChatHistory).count(),

        "total_feedback":
        db.query(Feedback).count(),

        "total_logs":
        db.query(AdminLog).count()

    }

# ==========================================================
# SYSTEM INFORMATION
# ==========================================================

def system_information(db: Session):

    return {

        "database": "SQLite",

        "users":
        db.query(User).count(),

        "faqs":
        db.query(FAQ).count(),

        "history":
        db.query(ChatHistory).count(),

        "feedback":
        db.query(Feedback).count()

    }

# ==========================================================
# END CRUD.PY
# ==========================================================