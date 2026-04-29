from fastapi import FastAPI
from enum import Enum 
from fastapi import Path,Query
from typing import Annotated 
from pydantic import BaseModel

app = FastAPI() 

class Item(BaseModel):
    name:str 
    age:int
    price:float
    description:str 
    



@app.get("/home/")

async def get_query_as_a_list(q:Annotated[list[str],Query(description="Enter the query")]):
    return q