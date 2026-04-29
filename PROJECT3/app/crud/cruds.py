from models.account import Account 
from models.todo import Todo 
from models.database import get_db
from utils.utils import get_hashed_password,verify_password 


async def registration(data):
    password = get_hashed_password(data.password)
    session = next(get_db())
    acc = Account(username=data.username,email=data.email,password=password)
    for todo in acc.todos:
        acc.todos.append(
            Todo(title=todo.title,description=todo.description)
        )

    session.add(acc)
    session.commit() 
    session.refresh(acc) 

    return acc





async def get_user(id:int):
    db = next(get_db())
    user = db.query(Account).filter(Account.id==id).first() 
    return {
        "user":user
    }
    



async def update_user(id:int,email:str ):

    db = next(get_db())
    user = db.query(Account).filter(Account.id==id).first() 
    user.email = email 
    db.add(user)
    db.commit() 
    db.refresh(user)
    return {
        "user":user
    }
    



async def delete_user(user_id:int):
    
     db = next(get_db()) 
     user = db.query(Account).filter(Account.id==user_id).first() 
     print(user)
     db.delete(user)
     db.commit() 
    #  db.refresh(user)
     return {
         "res":"user is deleted",   
     }
    