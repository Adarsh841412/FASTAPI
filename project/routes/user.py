from project.crud import create_user,read_users,update_user
from typing import List ,Annotated
from fastapi import APIRouter,Depends,Body
from sqlalchemy.orm import Session
from ..db import get_db

router = APIRouter() 


@router.get("/")

def get_users(db:Session=Depends(get_db)):

    return read_users(db)


@router.post("/create-user/")

async def create_user_api(
    name:str,
    emails:Annotated[List[str],Body()],
    db:Session=Depends(get_db),
    

):
   new_user = create_user(db,name,emails)
  
   return new_user 
    

@router.get("/update-user/")
async def update_user_api(db:Session=Depends(get_db)):
    user = update_user(db)
    return user 