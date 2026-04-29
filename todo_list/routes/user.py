from fastapi import APIRouter
from models import Account,Todo 


router = APIRouter() 

@router.get("/")
async def home_page():
    return "This is todo application"




# create account 

# @router.post("/registration/",)