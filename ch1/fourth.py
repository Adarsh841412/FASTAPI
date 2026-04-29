from typing import Annotated,Any
from fastapi import FastAPI, Body,Cookie,Request,Header
from pydantic import BaseModel, Field

app = FastAPI()

class Image(BaseModel):
    url:str
    name:str | None="sfdsdsd"

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: set[str] = set()
    image:Image

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Annotated[Item, Body()]):
    return item



# class Cookies(BaseModel):
   
#     session_id:str=Field(max_length=20)
#     facebook_tracker:str | None = None 
#     googall_tracker:str | None = None 


# @app.get("/items")
# async def handle_cookies(request:Request,cookies:Annotated[Cookies,Cookie()]):
#     print(request.cookies)
#     return cookies 



# class CustomHeaders(BaseModel):
#     # model_config = {"extra":"forbid"}
#     host:str
#     save_data:bool 
#     if_modified_since:str|None=None 
#     traceparent:str | None=None 
#     x_tag:list[str]=[]


# class CommonHeaders(BaseModel):
#     # model_config = {"extra": "forbid"}

#     host: str
#     save_data: bool
#     if_modified_since: str | None = None
#     traceparent: str | None = None
#     x_tag: list[str] = []

# @app.get("/items/")
# async def read_items(headers:Annotated[CommonHeaders,Header(convert_underscores=False)]):
#     return headers 




# class Item(BaseModel):
#     name:str 
#     description:str | None = None 
#     price:float 
#     tax:float | None = None 
#     tags:list[str]=[] 


# @app.post("/items/")
# async def create_item(item:Item) -> Item:
#     return item 


# @app.get("/items/")
# async def read_items() -> Item:
#     return Item(name="Portal Gun",price=42.0)



class Item(BaseModel):
    name:str 
    description:str|None = None 
    price:float 
    tax:float|None = None 
    tags:list[str]=[]



@app.post("/items/",response_model=Item)

async def create_item()->Any:
    return []









        
       
    
    


