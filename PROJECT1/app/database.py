from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:developer@localhost:5432/todo_db"

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    autocommit=False, # changes are not save automaticaally we must call commit
    autoflush=False, # automatich change sent to db or not
    bind=engine
)

Base = declarative_base()