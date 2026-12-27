'''
- Pydantic models validate API data.
- SQLAlchemy models represent database tables. '''

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

DATABASE_URL = "sqlite:///student_api/students.db"

engine = create_engine(
    DATABASE_URL,
    connect_args = {"check_same_thread": False}
)

Base.metadata.create_all(bind=engine)

#sessionmaker() creates a factory that produces database sessions.
SessionLocal = sessionmaker(
    autocommit= False,
    autoflush = False,
    bind = engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




'''import sqlite3

#If students.db doesn't exist, SQLite creates it.
connection = sqlite3.connect('students.db')

print("Database connection established.")

connection.close()'''
