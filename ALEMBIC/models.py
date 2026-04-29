from fastapi import FastAPI 
import sqlalchemy 
from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String,Integer
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

class Base(DeclarativeBase):
    pass


class Officer(Base):
    __tablename__ = 'officers'
    id :Mapped[int]= mapped_column(Integer, primary_key=True)
    username:Mapped[str] = mapped_column(String(50), nullable=False)
    email:Mapped[str] = mapped_column(String(100))


from sqlalchemy.orm import sessionmaker


from sqlalchemy import create_engine 
DATABASE_URL = "postgresql://postgres:developer@localhost:5432/mydb12"
engine = create_engine(DATABASE_URL,echo=True)


# sessionLocal = sessionmaker(bind=engine) 


# def get_db():
#     db = sessionLocal() 
#     try:
#        yield db 
#     finally:
#       db.close() 




