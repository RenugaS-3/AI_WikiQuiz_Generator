import os
from datetime import datetime, timezone 
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.dialects.mysql import LONGTEXT
from dotenv import load_dotenv 
load_dotenv()

DATABASE_URL = os.environ.get("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in .env file!")

# -------------------------------------------------------
# Create SQLAlchemy Engine
# MySQL URL must start with: mysql+pymysql://
# SQLite URL: sqlite:///./quiz_history.db
# -------------------------------------------------------
if DATABASE_URL.startswith("sqlite"):
    # Only SQLite requires 'check_same_thread'
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    # MySQL / PostgreSQL / others DO NOT use check_same_thread
    engine = create_engine(DATABASE_URL)


# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base model
Base = declarative_base()


# -------------------------------------------------------
# QUIZ MODEL (Stored in MySQL)
# -------------------------------------------------------
class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String(2048), nullable=False)
    title = Column(String(512), nullable=True)
    date_generated = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    scraped_content = Column(LONGTEXT, nullable=True)
    full_quiz_data = Column(LONGTEXT, nullable=True)


# -------------------------------------------------------
# Function to create tables in database
# -------------------------------------------------------
def create_tables():
    Base.metadata.create_all(bind=engine)


# -------------------------------------------------------
# Run directly for testing (optional)
# -------------------------------------------------------
if __name__ == "__main__":
    print(f"\nUsing DATABASE_URL: {DATABASE_URL}")
    print("Creating database tables...")
    create_tables()
    print("Tables created successfully!\n")
