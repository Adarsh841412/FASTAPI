from fastapi import FastAPI,Path,Query
# from pathlib import Path
from enum import Enum
from typing import Annotated
app = FastAPI()
import json 

# BASE_DIR = Path(__file__).resolve().parent.parent
# print(BASE_DIR)
# def load_data():
#     with open(BASE_DIR/'patients.json','r') as f :
#        data = json.load(f)
#     return data 

# @app.get("/")
# async def root():
#     return {'message':'Hello World'}



# * PATH PARAMETERS 

# @app.get("/items/{item_id}")

# async def read_items(item_id:str):
#     data = load_data() 
#     data = data.get(item_id)
#     return ("this is the id ",data)


#* enum class in path parameters 

# class ModelName(str,Enum):
#     alexnet = "alexnet"
#     resnet = "resnet"
#     lenet = "lenet"


# @app.get("/model/{model_name}")

# async def get_model(model_name:ModelName):
#     print(model_name,"ASDfsdfassfd")
#     if model_name == ModelName.alexnet:
#         return {"model_name":model_name,"message":"Deep learning alexnet model "}
    
#     elif model_name == ModelName.resnet:
#         return {"model_name":model_name , "message":"Deep learning resent model"}

#     elif model_name == ModelName.lenet :
#         return {"model_name":model_name , "message":"Deep learning lenet model"}   
    
 
# #  * path converted 

# @app.get("/path/{file_path:path}")
# async def read_path(file_path:str):
#     return {"file_path":file_path}



# * query parameters 

# @app.get("/items/")
# async def read_querys(skip:int=0, limit:int=10):
#      return "all set "


# @app.get("/price/")
# async def read_query(skip:int=10,limit:int | None = None):
#     return {skip+limit}


# * type conversion 

# @app.get("/pr/")
# async def type_conversion(lo:int=0,high:int=20,short:int):
#     print(short)
#     return "all is well "



# * combine query + path parmeter 


# @app.get("/q/{user_id}/pa/{name}/")
# async def qupa(user_id:int,name:str,q:str|None = None,short:bool=False):
#     return f"{user_id},{name},{q},{short}"


# from typing import Annotated
# from fastapi import FastAPI, Query


# @app.get("/df/")
# async def res(q:Annotated[str | None, Query(max_length=50)] = None,s:Annotated[str|None ,Query(min_length=12)]=None):
#     results = {"name":"aadarsh"}
#     if q:
#         results.update({"q":q})
#     if s:
#         results.update({"s":s})    
#     return results    


# @app.get("/as/")

# async def apple(q:Annotated[list[str],Query(title="enter the list",description="Afsfssfdfsdsafdfsafsdfsdsfdfsd",min_length=2)]):
#     return q



# * path parameter validation 

# @app.get("/url/{id}")
# async def validate_path(
#     id: Annotated[
#         int,
#         Path(
#             title="The ID of the item to get",
#             description="All is well"
#         )
#     ]
# ):
#     return {"id": id}



#*  path using annotated 
# @app.get('/items/{item_id}')
# async def get_item(item_id:Annotated[int,Path(gt=5,description="Item id aygi",title='This is the title',alias="id")]):
#     return item_id



# * without annoted path 

@app.get("/valiation/{id}")
async def getid(id:int=Path(title="give me your title",description="put your title")):
    return id
