from .models import User,Address 
from sqlalchemy.orm import Session
from sqlalchemy import insert,select
from typing import List




def read_users(db:Session):
    
    stmt = select(User)
    result = db.scalars(stmt)
    user = []
    for i in result:
        user.append(i)
    return user     

    # user = db.query(User).all() 
    # for u in user:
    #    print(u.addresses)
    # return user 

   


def create_user(db:Session,name:str,emails:list[str]):
   addresses_object = [Address(email_address=email) for email in emails]
   user = User(name=name,addresses=addresses_object)
   db.add_all([user])
   db.commit() 
   db.refresh(user) #* ye db ka latest data lata hai 

   return user 




def update_user(db:Session):
    user = db.query(User).filter_by(name="ankit dubey").first()
    # user.name="ankit dubey"
    # db.commit() 
    # db.refresh(user)
    if not user :
        return "user not exit"
    db.delete(user)
    db.commit() 
    
    # db.refresh(user)
    return "all set"