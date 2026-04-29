from fastapi import FastAPI 
import sqlalchemy 
from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String,Integer,DateTime
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

class Base(DeclarativeBase):
    pass


class Officer12(Base):
    __tablename__ = 'officer12'
    id :Mapped[int]= mapped_column(Integer, primary_key=True)
    username:Mapped[str] = mapped_column(String(50), nullable=False)
    email:Mapped[str] = mapped_column(String(100))
    full_name:Mapped[str]=mapped_column(String(50))

from sqlalchemy.orm import sessionmaker


from sqlalchemy import create_engine 
DATABASE_URL = "postgresql://postgres:developer@localhost:5432/mydb"
engine = create_engine(DATABASE_URL,echo=True)


# sessionLocal = sessionmaker(bind=engine) 


# def get_db():
#     db = sessionLocal() 
#     try:
#        yield db 
#     finally:
#       db.close() 




