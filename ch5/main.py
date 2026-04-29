from fastapi import FastAPI 
app = FastAPI() 
from sqlalchemy.orm import DeclarativeBase ,MappedColumn,Mapped,relationship
from sqlalchemy import String,ForeignKey,select,insert


from fastapi import FastAPI
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from .connect import get_db,engine
app = FastAPI()


# class Base(DeclarativeBase):
#     pass


# class User(Base):
#     __tablename__ = "users"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     name: Mapped[str] = mapped_column(String(30), unique=True)
#     fullname: Mapped[str] = mapped_column(String(30))

#     addresses: Mapped[list["Address"]] = relationship(
#         back_populates="user",
#         cascade="all, delete-orphan"
#     )

#     def __repr__(self) -> str:
#         return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"


# class Address(Base):
#     __tablename__ = "address"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
#     email: Mapped[str] = mapped_column(String(30))

#     user: Mapped["User"] = relationship(back_populates="addresses")

#     def __repr__(self) -> str:
#         return f"Address(id={self.id!r}, email={self.email!r})"
    



# # * creating an enigne 
# Base.metadata.create_all(engine)



# def handle_DbOperation():
#     session = next(get_db())
    
#     # new_user = User(name="aadarsh",fullname="AadarshDubey",addresses=[Address(email="ada@gmail.com"),Address(email="adarsh@gamail.com")])
#     # session.add(new_user)
#     # session.commit() 
#     # session.refresh(new_user)
#     # session.close()

#     new_user = User(name="ankit12",fullname="ankitdubey",addresses=[Address(email="ank@gmail.com"),Address(email="aniket@gmail.com")])
#     session.add(new_user)
#     session.commit() 
#     session.refresh(new_user)
#     session.close() 


# # handle_DbOperation()

# def fetch_user():
#     stmt = select(Address)
#     session = next(get_db())
#     result =  session.scalars(stmt)
#     for i in result:
#         print(i.user)
    

# fetch_user() 





# # * update all data 

# # def update_data():
# #     session = next(get_db())
# #     user = session.query(User).filter_by(name='aadarsh').first()
# #     user.fullname="adarsh"
# #     session.add(user)
# #     session.commit()
# #     session.refresh(user)
# #     session.close() 

# # update_data()    


# # def delete_user():
# #     session = next(get_db())
# #     user = session.query(User).where(id==1)
    
# #     print(user)


# # * 

# def understand_query():
#     print("from this point query is started")
#     session = next(get_db())

#     # * select all users 

#     # users = session.query(User).all()
   
#     # * filter by 
#     # users = session.query(User).filter_by(name="ankit")
#     # for user in users:
#     #     print(user)
   

#    #* select user with name start by "ed"
    
#     # users = session.query(User).filter(User.name.like('%ki%')).all()
#     # for user in users:
#     #     print(user)

    
#     # * orderng results 
    
#     # users = session.query(User).order_by(User.name).all() 
#     # print(users)

# #   * limiting result 
#     # users = session.query(User).limit(5).all() 
#     # print(users)

#     # * offest 

#     # users = session.query(User).offset(1).all()
#     # print(users)

# #    * joins 

#     # result = session.query(User).join(Address).distinct().all() 
#     # for i in result:
#     #     print(i)
#     #     print()
#     #     print() 
#     #     print() 
#         #  * alecmy 2.0 style 
#     # stmt = select(User).join(User.addresses).distinct()
#     # print(session.scalars(stmt).all())



# # *       aggreagation  
#     # user = session.query(User).select_from(User).all() 
#     # print(user)

#     from sqlalchemy import func
#     # user_count = session.query(func.count(User.id)).select_from(User).scalar()
#     # print("no of users",user_count)


#     # user_count_With_same_name = session.query(User.name,func.count(User.name)).group_by(User.name).all()
#     # print(user_count_With_same_name)
   
#     # count_user_with_same_fullname = session.query(User.fullname,func.count(User.fullname)).group_by(User.fullname).order_by(func.count(User.id).desc()).all()
#     # print(count_user_with_same_fullname)
  



# # *  subquery 
     
#     # subq = session.query(Address.user_id).subquery() 
#     # users = session.query(User).filter(User.id.in_(subq)).all() 
#     # print(users)
    

# # understand_query()        




# * many to many relationship 



from typing import List 
from sqlalchemy import Table ,String,Column,ForeignKey 
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,relationship


class Base(DeclarativeBase):
    pass


# * association tables 

# student_course = Table(

#     "student_course",
#     Base.metadata ,
#     Column("student_id",ForeignKey("students.id"),primary_key=True),
#     Column("course_id",ForeignKey("courses.id"),primary_key=True),

# )



# class Student(Base):
#     __tablename__ = "students"
#     id:Mapped[int] = mapped_column(primary_key=True)
#     name:Mapped[str] = mapped_column(String(50))
#     courses:Mapped[List["Course"]] = relationship(
#         secondary=student_course,
#         back_populates="students"
#     )



# class Course(Base):
#     __tablename__ = "courses"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     name: Mapped[str] = mapped_column(String(50))

#     students: Mapped[List["Student"]] = relationship(
#         secondary=student_course,
#         back_populates="courses"
#     )



# Base.metadata.create_all(engine)


# # * insert data 

# def insert_data():

#     session = next(get_db())
    
#     c1 = Course(name="Python")
#     c2 = Course(name="sql")
#     c3 = Course(name="FastAPI")

#     s1 = Student(name="Adarsh")
#     s2 = Student(name="Rahul")

#     s1.courses.append(c1)
#     s1.courses.append(c2)

#     s2.courses.append(c2)
#     s2.courses.append(c3)

#     session.add_all([s1,s2])
#     session.commit() 
    


# # insert_data()


# def handle_it():
#     with next(get_db()) as session:
#       students = session.get(Student,3)
#       stmt = select(Course).where(Course.name == "sql")
#       course = session.scalars(stmt).first() 
#       students.courses.remove(course)
#       session.commit()


   
