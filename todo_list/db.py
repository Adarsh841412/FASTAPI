from sqlalchemy import create_engine 
from models import Base 
from sqlalchemy.orm import sessionmaker  

DATABASE_URL = "postgresql://postgres:developer@localhost:5432/todolist" 
engine = create_engine(DATABASE_URL,echo=True)

SessionLocal = sessionmaker(bind=engine)

def get_db():
   db = SessionLocal() 
   try:
       yield db 

   finally :
       db.close() 




