"""
==========================================================
AI FAQ CHATBOT
DATABASE CONFIGURATION
database.py
==========================================================
"""
print("Database.py Started")
from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

# ==========================================================
# DATABASE CONFIGURATION
# ==========================================================
DATABASE_URL = "sqlite:///./ai_faq_chatbot.db"

# ==========================================================
# SQLALCHEMY ENGINE
# ==========================================================

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    },
    echo=False
)

# ==========================================================
# SESSION FACTORY
# ==========================================================

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ==========================================================
# BASE CLASS
# ==========================================================

Base = declarative_base()

# ==========================================================
# DATABASE DEPENDENCY
# ==========================================================

def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()

# ==========================================================
# CREATE DATABASE
# ==========================================================

def create_database():

    try:

        Base.metadata.create_all(bind=engine)

        print("=" * 60)
        print("✅ SQLite Database Created Successfully")
        print("=" * 60)

    except SQLAlchemyError as error:

        print("=" * 60)
        print("❌ Database Error")
        print(error)
        print("=" * 60)

# ==========================================================
# DROP DATABASE
# ==========================================================

def drop_database():

    try:

        Base.metadata.drop_all(bind=engine)

        print("=" * 60)
        print("⚠ Database Dropped Successfully")
        print("=" * 60)

    except SQLAlchemyError as error:

        print(error)

# ==========================================================
# TEST DATABASE CONNECTION
# ==========================================================

def test_connection():

    db = SessionLocal()

    try:

        db.execute(text("SELECT 1"))

        print("=" * 60)
        print("✅ Database Connection Successful")
        print("=" * 60)

    except Exception as error:

        print("=" * 60)
        print("❌ Database Connection Failed")
        print(error)
        print("=" * 60)

    finally:

        db.close()

# ==========================================================
# DATABASE INFORMATION
# ==========================================================

def database_info():

    print("=" * 60)

    print("Database :", DATABASE_URL)

    print("Engine   :", engine)

    print("Session  :", SessionLocal)

    print("Status   : Ready")

    print("=" * 60)

# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":

    print()

    print("=" * 60)

    print("AI FAQ CHATBOT DATABASE")

    print("=" * 60)

    database_info()

    create_database()

    test_connection()

    print()

    print("Database Ready 🚀")

    print("=" * 60)