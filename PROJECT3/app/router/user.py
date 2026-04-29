from typing import Annotated
from fastapi import APIRouter,Depends,Body,Request,BackgroundTasks
from schema.account_schema import AccountSchema,LoginSchema,UpdateSchema
from crud.cruds import registration ,get_user,update_user,delete_user
from crud.backgroundtask import write_log 
from models.account import Account 
from models.database import get_db 
from sqlalchemy.orm import Session
from fastapi import HTTPException 
from utils.utils import verify_password ,get_hashed_password
from utils.jwt import create_access_token,verify_token
user_router = APIRouter() 

from crud.backgroundtask import * 


@user_router.get("/")
async def Home():
    return "This is user application "


@user_router.post("/registration/")
async def registration_user(user:Annotated[AccountSchema,Body(...)]):
    data = await registration(user)
    return data 
 


@user_router.post("/login/")
async def login_user(background_tasks:BackgroundTasks,user:Annotated[LoginSchema,Body(...,description="enter your login details")],db:Session=Depends(get_db)):
    
    db_user = db.query(Account).filter(Account.email==user.email).first() 
   
    if not db_user:
      raise HTTPException(status_code=404 ,detail="user not found")
    
    print(db_user.password)

    print(verify_password(user.password,db_user.password))
    if not verify_password(user.password,db_user.password):
        raise HTTPException(status_code=404 , detail="password invalid")

    generate_token = create_access_token({"username":db_user.username})
    message = f"User {db_user.username} logged in\n"
    background_tasks.add_task(write_log, message)
    return {
        "user":user,
         "token":generate_token
    }



@user_router.get("/get-user/{id}/")
async def get_requested_user(id:int,user=Depends(verify_token)):
    
    return {
        "user":await get_user(id)
    }
    



@user_router.patch("/update-user/{id}")

async def update_requested_user(id:int,data:Annotated[UpdateSchema | None ,Body(description="enter detail that's you want to update")]):
   
  print(data)
  return {
     "user":await update_user(id=id,email=data.email)
  }



    
@user_router.delete("/delete-user/{id}")

async def delete_requested_user(id:int):
  print(id)
  return {
     "user":await delete_user(user_id=id)
  }







