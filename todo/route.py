from fastapi import FastAPI,Body,status,Request,Response
from pydantic import BaseModel,Field
from .data import todos 
from typing import Annotated 
from uuid import UUID,uuid4
from jose import jwt 
from datetime import datetime,timedelta 
from .token import *
import time 
from .middelware import process_time,DetectApiEndPoint
app = FastAPI() 




#  app.add_middleware(MyMiddleware)
app.middleware('http')(process_time)
app.add_middleware(DetectApiEndPoint)

# * here i try to login 
@app.post("/login/")
def login(username:str,password:str):
     token = create_access_token({"sub":username})
     return {
          "access_token":token,
          "token_type":"bearer"
     }





# * first i will get all the data 

@app.get("/get-todo/",status_code=200)

async def get_todo(user=Depends(verify_token)):
    return todos



# * now i will perform the post request 

class CreateTodo(BaseModel):
    id:UUID=Field(default_factory=uuid4)
    title:str | None = "The power of mind"
    completed:bool | None = True 



# * create todo 

@app.post("/create-todo/")
async def create_todo(todo : Annotated[CreateTodo,Body(...,description="Item must be filled")],user=Depends(verify_token)):   
      print(type(todo))
      todos.append(todo)
      print(todo)
      return todo  


# * update todo 

@app.patch("/update-todo/{id}")
async def update_todo(id:int,title:str,user=Depends(verify_token)):
     todo = next((todo for todo in todos if todo.get("id")==id),None)
     todo["title"]=title
     return "hello bro "
     
# * delete todo 

@app.delete("/update-todo/delete/{id}",status_code=status.HTTP_200_OK)

async def delete_todo(id:str,user=Depends(verify_token),):
   
      id = int(id)
      todo = next((todo for todo in todos if todo.get("id")==id),None)
      todos.remove(todo)
      return "hello "




