from fastapi import FastAPI 
import sqlalchemy 
from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

app = FastAPI() 

@app.get("/")
async def home():
    print("version is " ,sqlalchemy.__version__)
    return "this is home route"



class Base(DeclarativeBase):
    pass 

class User(Base):
    __tablename__ = "user_account"  # it define name of tabel
    id:Mapped[int] = mapped_column(primary_key=True) # mapped used for giving datatype
    name:Mapped[str] = mapped_column(String(30),unique=True)
    addresses:Mapped[List["Address"]] = relationship(
        back_populates="user" ,cascade="all, delete-orphan"
    )
    def __repr__(self) ->str :
        return f"User(id = {self.id!r}, name={self.name!r})"


class Address(Base):
    __tablename__ = "address"  
    id:Mapped[int]  = mapped_column(primary_key=True)
    email_address:Mapped[str] = mapped_column(String)
    user_id:Mapped[int] = mapped_column(ForeignKey("user_account.id"))
    user:Mapped["User"] = relationship(back_populates="addresses")
    
    def __repr__(self) ->str:
        return f"Address(id={self.id!r},email_address={self.email_address})"
    


# * creating an engine 

from sqlalchemy import create_engine 
DATABASE_URL = "postgresql://postgres:developer@localhost:5432/mydb"
engine = create_engine(DATABASE_URL,echo=True)

# with engine.connect() as conn:
#     conn.execute("CREATE DATABASE mydb")

# * creating an schema 

Base.metadata.create_all(engine)


# * now we insert data in database , so for this we use sessions 

from sqlalchemy.orm import Session 

# with Session(engine) as session:

#     ankit = User(
#         name="ankit",
#         addresses = [
#             Address(email_address="ada@gmail.com"),
#             Address(email_address="ankit@gmail.com")
#         ]
#     )

#     pranav= User(
#         name="pranav",
#         addresses = [
#             Address(email_address="pra@gmail.com"),
#             Address(email_address="pranav@gmail.com"),
#         ]
#     )
#     session.add_all([ankit,pranav])
#     session.commit() 



# * understand select statment 

from sqlalchemy import select 
session = Session(engine)

# * normal select 
stmt_user = select(User)
users = session.scalars(stmt_user)

# for user in users:
#     print(user)

stmt_address = select(Address)
addresses = session.scalars(stmt_address)

# for address in addresses:
#     print(address)


# * select with where condition 

stmt = stmt_user.where(User.name=="ankit")
# print(stmt)

# result = session.scalars(stmt)
# for data in result:
#     print(data)



# * multiple condition 

# from sqlalchemy import and_,or_ 

# stmt = select(User).where(and_(User.name=="ankit",User.id==1))
# result = session.scalars(stmt)
# data={}
# for i in result:
#    data= i

# print("FDSsdf",data)



# * in operator 

# stmt = select(User).where(User.name.in_(["ankit","pranav"]))
# result = session.scalars(stmt)

# for i in result:
#     print(i)


# # * like for pattern matching 

# stmt = select(User).where(User.name.like("%it%"))
# result = session.scalars(stmt)

# # for i in result:
# #     print(i)




# with Session(engine) as sess:

#         pranav12 = User(
#             name="pranav12",
#             addresses=[
#                 Address(email_address="pranav12@gmail.com"),
#                 Address(email_address="rahul1@gmail.com")
#             ]
#         ),
#     ankit = User(
#         name="ankit",
#         addresses=[
#                 Address(email_address="pranav12@gmail.com"),
#                 Address(email_address="rahul1@gmail.com"),
#         ]
#     )

#     sess.add_all([ankit,pranav12])
#     sess.commit()



# # * order by 

# stmt = select(User).order_by(User.name) #* by default asc hota hai 
# result = session.scalars(stmt)



# print(result)
# for i in result:
#     print(i)


# * limit offset 

# stmt1 = select(User).limit(2)
# stmt2 = select(User).offset(1)

# result1 = session.scalars(stmt1)
# result2 = session.scalars(stmt2)

# for i in result1:
#     print(i)

# for i in result2:
#     print(i)




# # * specific column select 

# stmt = select(User.name,User.id)
# result = session.scalars(stmt)

# for i in result :
#     print(i)



# * one result only 


# result = session.scalars(select(User)).first()

# print(result)


# * count how many users are there 

# from sqlalchemy import func 
# stmt = select(func.count()).select_from(User)

# count = session.scalar(stmt)
# print(count)



# * joins 

# stmt = select(User).join(User.addresses).distinct()
# result = session.scalars(stmt)

# for i in result :
#     print(i)

# * filtering on related table 

# stmt = select(User).join(User.addresses).where(Address.email_address=="pra@gmail.com")
# result = session.scalars(stmt)

# for i in result :
#     print(i)


# * exists 

# from sqlalchemy import exists

# stmt = select(User).where(
#     exists().where(Address.user_id == User.id)
# )
# result = session.scalars(stmt)
# for i in result :
#     print(i)



# * make changes 

# stmt = select(User) .where(User.name == "ankit")
# ankit = session.scalars(stmt).one() 
# print(ankit)

# ankit.addresses.append(Address(email_address="ankit123@gmail.com"))
# session.commit() 


# * delete 

pranav= session.get(User,3)
session.delete(pranav)


stmt_user = select(User)
users = session.scalars(stmt_user)

for user in users:
    print(user)