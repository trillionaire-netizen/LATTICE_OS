from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import sessionmaker, relationship, DeclarativeBase # <--- IMPORT UPDATED
from datetime import datetime

# 1. THE FILE PATH
DATABASE_URL = "sqlite:///./lattice.db"

# 2. THE ENGINE
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# 3. THE SESSION MAKER
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. THE BASE (Updated for SQLAlchemy 2.0)
class Base(DeclarativeBase):
    pass

# --- THE TABLES ---

class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, index=True)
    subject = Column(String, index=True)
    topic = Column(String)      
    difficulty = Column(String) 
    
    options_json = Column(String) 
    correct_option = Column(String)
    
    mistake_count = Column(Integer, default=0)
    is_bookmarked = Column(Boolean, default=False)

class QuizSession(Base):
    __tablename__ = "quiz_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(DateTime, default=datetime.now)
    total_score = Column(Integer, default=0)
    
    answers = relationship("QuizAnswer", back_populates="session")

class QuizAnswer(Base):
    __tablename__ = "quiz_answers"
    
    id = Column(Integer, primary_key=True, index=True)
    
    session_id = Column(Integer, ForeignKey("quiz_sessions.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    
    user_choice = Column(String)
    is_correct = Column(Boolean)
    
    session = relationship("QuizSession", back_populates="answers")

# 5. THE BUILDER
def init_db():
    Base.metadata.create_all(bind=engine)