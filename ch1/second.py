from typing import Annotated, Literal
from fastapi import FastAPI, Query,Body
from pydantic import BaseModel, Field


app = FastAPI() 

# class Item(BaseModel):
#     name:str 
#     description:str | None = None 
#     price:float 
#     tax:float | None = None 


# @app.get("/items/", response_class=HTMLResponse)
# async def form():
#     return """
#     <form action="/items/" method="post">
    
#     Name:<br>
#     <input type="text" name="name"><br><br>

#     Description:<br>
#     <input type="text" name="description"><br><br>

#     Price:<br>
#     <input type="number" step="0.01" name="price"><br><br>

#     Tax:<br>
#     <input type="number" step="0.01" name="tax"><br><br>

#     <button type="submit">Submit</button>

#     </form>
#     """

# @app.post("/items/")
# async def create_item(
#     name: str = Form(...),
#     description: str = Form(None),
#     price: float = Form(...),
#     tax: float = Form(None)
# ):
#     return {
#         "name":name,
#         "description":description,
#         "price":price,
#         "tax":tax
#     }


# * how to send post , get and html 

# class Item(BaseModel):
#     name:str | None = "Adarsh"
#     age:int 
#     price : float 



# @app.get("/user/",response_class=HTMLResponse)  

# async def create_user():

#     return """
# <form method="POST",action="/user"> 

# <input placeholder = "Enter your name" name="name">
# <br>
# <input placeholder = "Enter your age" name = "age" >
# <br>
# <input placeholder = "Enter price" name="price">
# <br>
# <button> submit </button>
# </form>

#      """


# @app.post("/user")
# async def create_users(user:Item):
#     print("AFDfsd")
#     return {
#         "name":user.name ,
#         "age":user.age,
#         "price":user.price
#     }

# items = [
#     {"id":1,"created_at":5,"updated_at":10},
#     {"id":2,"created_at":2,"updated_at":7},
#     {"id":3,"created_at":8,"updated_at":9},
# ]

# class FilterParams(BaseModel):
#     model_config={'extra':'forbid'}
#     limit:int = Field(100,gt=0,le=100)
#     offset:int=Field(0,ge=0)
#     order_by:Literal['created_at',"updated_at"]="created_at"
#     tags:list[str]=[]


# @app.get("/items/")
# async def read_items(filter_query:Annotated[FilterParams,Query()]):
    
#     if filter_query.order_by == 'created_at':
#         data = sorted(items,key=lambda x:x['created_at'])
#     else:
#         data = sorted(items,key=lambda x:x['updated_at'])

#     return data 




# *APPLY MULTIPLE BODY PARAMETERS 
# from fastapi import Depends

# class Item(BaseModel):
#     name:str
#     description:str | None = "adarsh"
#     price :float | None = 20 
#     tax :float |None = 12.23


# @app.get("/bas")    

# async def val(item:Item=Depends()):
#     return item


class Item(BaseModel):
    name: str
    price: float
    description: str | None = None


@app.post("/example3/",description="this is the box")
async def example3(
    item: Item = Body(
        ..., 
        examples={
            "example1": {
                "value": {
                    "name": "Mango",
                    "price": 30,
                    "description": "Tropical fruit"
                },
                "summary": "A normal item",
                "description": "This is a simple example",

            }
        }
    )
):
    return item