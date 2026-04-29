from fastapi import FastAPI 
from sqlalchemy.orm import Mapped,mapped_column ,relationship
from sqlalchemy import Interval,String ,Integer,Boolean 
from typing import List
from sqlalchemy.orm import DeclarativeBase 
from sqlalchemy import ForeignKey 

class Base(DeclarativeBase):
    pass 



class Account(Base):
    __tablename__ = "account"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    username:Mapped[str]=mapped_column(String(30),nullable=False,unique=True)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    email:Mapped[str]=mapped_column(String)
    todos:Mapped["Todo"]=relationship(back_populates="account",cascade="all, delete")


class Todo(Base):
    __tablename__ = "todos"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    title:Mapped[str]=mapped_column(String(100),nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)
    account_id:Mapped[int]=mapped_column(ForeignKey("account.id"))
    account:Mapped["Account"]=relationship(back_populates="todos")
 




