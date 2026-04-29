from fastapi import FastAPI,Query,Path,Body,Cookie,Header,status,Form,Depends,HTTPException
from typing import Annotated 
from pydantic import BaseModel,EmailStr
from enum import Enum 
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, Field

app = FastAPI()



# class Item(BaseModel):
#     name: str
#     description: str | None = None
#     price: float
#     tax: float = 10.5


# items = {
#     "foo": {"name": "Foo", "price": 50.2},
#     "bar": {"name": "Bar", "description": "The Bar fighters", "price": 62, "tax": 20.2},
#     "baz": {
#         "name": "Baz",
#         "description": "There goes my baz",
#         "price": 50.2,
#         "tax": 10.5,
#     },
# }


# @app.get(
#     "/items/{item_id}/name",
#     response_model=Item,
#     response_model_include={"name", "description"},
# )
# async def read_item_name(item_id: str):
#     return items[item_id]


# @app.get("/items/{item_id}/public", response_model=Item, response_model_exclude={"tax"})
# async def read_item_public_data(item_id: str):
#     return items[item_id]





# class UserIn(BaseModel):
#     username:str 
#     password:str 
#     email:EmailStr 
#     full_name:str|None = None 


# class UserOut(BaseModel):
#     username:str 
#     email:EmailStr 
#     full_name:str|None=None 


# class UserInDB(BaseModel):
#     username:str 
#     hashed_password:str 
#     email:EmailStr 
#     full_name:str | None=None 



# def fake_password_hasher(raw_password:str):
#     return "supersecret" + raw_password 


# def fake_save_user(user_in:UserIn):
#     print(user_in.model_dump())
#     hashed_password = fake_password_hasher(user_in.password)
#     user_in_db = UserInDB(**user_in.model_dump(),hashed_password=hashed_password)
#     print("user saved! ... not really ")
#     return user_in_db


# @app.post("/user/",response_model=UserOut)

# async def create_user(user_in:UserIn):
#     user_saved = fake_save_user(user_in)
#     return user_saved 


# class Item(BaseModel):
#     name:str 
#     clr:str 
#     age:int 

# class Item1(BaseModel):
#     name:str 
#     clr:str 
#     age:int 
#     ht:int

# class ItemRes(BaseModel):
#     name:str 
#     clr:str 


# @app.post("/item/",response_model=ItemRes | Item1)
# async def get_item(item:Item1):
#     return item 




# @app.get("/keyw/", response_model=dict[str, float],status_code=status.HTTP_201_CREATED)
# async def read_keyword_weights():
#     return {"foo": 2.3, "bar": 3.4}

# class UserLogin(BaseModel):
#     username:str 
#     password:str

# @app.post("/login/")
# async def create_user(username:Annotated[UserLogin,Form()]):
#     return {"username":username}


# * understand tags 

# from fastapi import FastAPI

# app = FastAPI()

# class Tags(Enum):
#     items = "items"
#     users = "users"

# @app.get("/users/", tags=[Tags.items])
# async def get_users():
#     return ["user1", "user2"]

# @app.get("/items/", tags=[Tags.users])
# async def get_items():
#     return ["item1", "item2"]



# * json encoder 


# class Item(BaseModel):
#     name:str 
#     clr:str 

# data = {} 

# @app.post('/name/')
# async def get_name(per:Item):
#     print("Dffdsds")
#     data1 = jsonable_encoder(per)
#     data['item']=data1
#     return data1


# * Hanlding errors 


from fastapi import FastAPI , HTTPException

# items ={"foo","The Foo Wrestlers"}

# @app.get("/items/{item_id}")

# async def read_item(item_id:str):
#     if item_id not in items:
#         raise HTTPException(status_code=404,detail="Item not found",headers={"adarsh":"There goes my error"})
#     return items
    


# * making custom error handler 

from fastapi import FastAPI,Request 
from fastapi.responses import JSONResponse 
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from fastapi.exceptions import RequestValidationError

# class UnicornException(Exception):
#     def __init__(self,name:str):
#         self.name = name 


# @app.exception_handler(UnicornException)

# async def unicorn_exception_handler(request:Request,exc:UnicornException):
      
#       return JSONResponse(
#            status_code=418,
#            content={
#                 "message":f"Oops! {exc.name} did something"
#            }
#       )


# @app.get("/unicorns/{name}")

# async def read_unicorn(name:str):
#      if name == "yolo":
#         raise UnicornException(name=name)

#      return {"unicorn_name": name}
     



# @app.exception_handler(RequestValidationError)
# async def validation_exception_handler(request,exc:RequestValidationError):
#     message = "Validations errors"

#     for error in exc.errors():
#         message += f"\nField: {error['loc']}, Error: {error['msg']}"

#     return PlainTextResponse(message, status_code=400)

# class Item(BaseModel):
#     name: str = Field(min_length=3, max_length=20)
#     price: float = Field(gt=0)
#     quantity: int = Field(ge=1)



# @app.post("/items/")
# async def create_item(item: Item):
#     return {
#         "message": "Item created successfully",
#         "item": item
#     }




# from fastapi import FastAPI, HTTPException
# from starlette.exceptions import HTTPException as StarletteHTTPException
# from fastapi.responses import PlainTextResponse

# app = FastAPI()


# @app.exception_handler(StarletteHTTPException)
# async def http_exception_handler(request, exc):
#     breakpoint()
#     print("all good")
#     return PlainTextResponse(str(exc.detail), status_code=exc.status_code)


# @app.get("/items/{item_id}")
# async def read_item(item_id: int):

#     if item_id != 1:
#         print("how are you ")
#         raise HTTPException(status_code=404, detail="Item not found")

#     return {"item_id": item_id}



# * understand dependecies in fastapi , here i pass it as a function 


# async def common_parameters(q:str|None=None ,skip:int=0,limit:int=100):
#     return {"q":q,"skip":skip,"limit":limit}


# @app.get("/items/")
# async def read_items(commons:Annotated[dict,Depends(common_parameters)]):
#     return commons


# @app.get("/users/")
# async def read_users(commons:Annotated[dict,Depends(common_parameters)]):
#     return commons 


# * here i pass depenedecis as a class


# fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


# class CommonQueryParams:
#     def __init__(self,q:str|None="asd",skip:int=0,limit:int=100):
#         self.q = q 
#         self.skip = skip 
#         self.limit = limit 




# @app.get("/items/")

# async def get_item(com:Annotated[CommonQueryParams,Depends(CommonQueryParams)]):
   
#     response = {} 
#     print("Fafsdsfdfd")
#     print("SDAFfsdf")
#     print("FSDAfsfdsd")
#     print("fdfsfd")

#     print("fdsdsdf",com.skip)
#     if com.q:
#         response.update({"q":com.q})
    
    
#     items = fake_items_db[com.skip:com.skip+com.limit]  
#     print(items)
#     response.update({"items":items})  
#     return response 




# * subdependecies 


# def query_extractor(q:str | None = None):
#     return q 


# def query_or_cookie_extractor(
#     q:Annotated[str,Depends(query_extractor)],

# ):
#     if not q:
#         return "hello world"
#     return q 



# @app.get("/items/")
# async def read_query(
#     query_or_default:Annotated[str,Depends(query_or_cookie_extractor)]
# ):
#      return {"q_or_cookies":query_or_default}



# # * handle global exception 


# async def verify_token(x_token:Annotated[str,Header()]):

#     if x_token != "fake-super-secret-token":
#         print("dfsdfsdfs")
#         raise HTTPException(status_code=400,detail="X-token header invalid ")
#     return x_token


# async def verify_key(x_key:Annotated[str,Header()]):
#     if x_key != "fake-super-secret-key":
#         raise HTTPException(status_code=400 , detail="X-key header invalid")
#     return x_key


# app = FastAPI(dependencies=[Depends(verify_token),Depends(verify_key)])



# @app.get("/items/")

# async def get_items():
#     return "hello world"




# * MIDDELWARE 

@app.middleware("http")
async def hello(request: Request, call_next):
    print("hello world")

    response = await call_next(request)
    print(response)
    return response


@app.middleware("http")
async def get_data(request:Request,call_next):
    print("hello get data")
    response = await call_next(request)
    response.headers['x-process-time']="ankit dubey"
    return response 

@app.get("/items/")
async def get_items():
    print("all set")
    return "how are you"