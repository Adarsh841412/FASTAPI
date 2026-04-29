from fastapi import FastAPI ,Path,Query,Body ,Cookie,Header ,Form 
from fastapi.responses import HTMLResponse
from typing import Annotated ,Any
from pathlib import Path as pd 
import json 
from pydantic import BaseModel,Field,EmailStr
from fastapi import Depends
from fastapi import Form
from enum import Enum 

BASE_DIR = pd(__file__).resolve().parent.parent
print(BASE_DIR)
def load_data():
    with open(BASE_DIR/'patients.json','r') as f:
       data = json.load(f)
    return data 

# print(load_data())
app = FastAPI() 


# @app.get("/")
# async def queryparm():
#     return "hello world "


# @app.get("/riya/{id}/{query_id}")

# async def latest(id:Annotated[int|None,Path(description="fill the id",ge=1, le=100)],query_id:int,):
#     return f"This is id {id} {query_id}"



# @app.get("/get_data/{id}")

# async def collect_data(id:str):
#     data = load_data() 
#     return data.get(id)
 


# @app.get("/query/{id}/")
# async def queryPath(id:Annotated[int|None, Path(ge=0,le=100,description="all good")],name:Annotated[list[str],Query(description="Enter your name",min_length=2)]=["riya","dhanveer"]):
#     return f"This is your id {id} and yours name is {name}"




# class Item(BaseModel):
#     name :str|None="ADARSH"
#     price:int = Field(...,ge=0 , le=34)
#     description:str 


# Body(...) → tells FastAPI: look in the JSON body, not query/path params.

# @app.post("/body/")

# async def get_body(item:Annotated[Item,Body(...,embed=True)]):
#     return item


# class User(BaseModel):
#     ht:int|None=10
#     clr:str |None = "red"
#     income:int |None =12334


# @app.post("/user/")

# async def get_user(user:User=Depends(),item:Item=Depends()):
#     return f"{user},{item}"


# users={}
# @app.get("/create_user/",response_class=HTMLResponse)

# async def create_user():
#     return """
     
# <form method="post"> 

# <input placeholder="Enter your name" name="name">
# <br>
# <input type=Number placeholder="Enter your age" name="age">
# <br>
# <input placeholder="Enter your location" name="location">
# <br>
# <button> submit </button>
# </form>
     

#     """

# async def item_form(
#     name:str = Form(...),
#     age:int = Form(...),
#     location:str = Form(...)
# ):
#     return Item(name=name, age=age, location=location)



# @app.post("/create_user/")

# async def get_user(user:Item=Depends(item_form)):
    
#     return user








# from typing import Annotated

# from fastapi import Body, FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# class Item(BaseModel):
#     name: str
#     description: str | None = None
#     price: float
#     tax: float | None = None


# class User(BaseModel):
#     username: str
#     full_name: str | None = None


# @app.put("/items/{item_id}")
# async def update_item(
#     item_id: int,
#     clr:str,
#     *,
#     item: Item,
#     user: User,
#     importance: Annotated[int, Body(gt=0)],
#     q: str | None = None,
# ):
#     results = {"item_id": item_id,"clr":clr, "item": item, "user": user, "importance": importance}
#     if q:
#         results.update({"q": q})
#     return results




# *revise fast api 


# @app.get('/path/{id}/')

# async def path_para(id:Annotated[int|None,Path(description="i am good")]):
#     return f"{id}"


# class Item(str,Enum):
#     alexnet='alexnet'
#     resnet='resnet'
#     telnet='telnet'


# @app.get("/enum/{item:path}")   
# async def get_item(item:str):
#     return item

# class Item(BaseModel):
#     model_config={'extra':'forbid'}
#     name :str = "adarsh"
#     ht:int = Field(ge=0,le=45)


# @app.get("/item/")

# async def get_item(q:Annotated[Item,Query(description="All set")]):
#     return f"all good how are your {q}"


# def get_name():
#     return "Adarsh"

# @app.get("/")
# async def read_root(name: str = Depends(get_name)):
#     return {"name": name}


# *Body parameter 

# @app.post("/")
# async def body_para(q:Annotated[dict,Body(embed=True)]):
#     return q



# class Image(BaseModel):
#     url:str
#     name:str | None="sfdsdsd"

# class Item(BaseModel):
#     name: str
#     description: str | None = None
#     price: float
#     tax: float | None = None
#     tags: set[str] = set()
#     image:Image

# @app.post("/item/")

# async def get_item(item:Annotated[Item,Body()]):
#     return item 



# # * cookies in fast api 
# class Cookies(BaseModel):
#     session_id:str=Field(max_length=20)
#     facebook_tracker:str | None = None 
#     googall_tracker:str | None = None 
# @app.get("/cookies/")
# async def get_cookies(q:Annotated[Cookies,Cookie()]):
#     return q


# * understand -> 

# class Item(BaseModel):
#     name:str
#     clr:str 


# @app.get("/")

# async def get_item()->Any:
#     return [
# Item(name="ASsdf",clr="red"),
# Item(name="SFDsfd",clr="fsadds")
#     ]






# class Item(BaseModel):
#     name:str 
#     age :int 



# @app.post("/item/",response_model=Item,response_model_include={"name"})

# async def get_item(q:Annotated[Item,Body()])->Item :
#     return q
    





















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



# Form 


# @app.post("/login/",tags=["login"])

# async def get_user(username:Annotated[str,Form()],password:Annotated[str,Form()]):
#     return username




# @app.post("/login1/",tags=["luser"])

# async def get_user1(username:Annotated[str,Form()],password:Annotated[str,Form()]):
#     return username



# * UNDERSTAND JWT 


from jose import jwt 
from datetime import datetime ,timedelta 

SECRET_KEY = 'mysecretkey'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRES_MINUTES = 30 


fake_user = {
    "username": "adarsh",
    "password": "1234"
}


def create_access_token(data:dict):
    to_encode = data.copy() 
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    to_encode.update({'exp':expire})

    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token 



# * login endpoint 

from fastapi import HTTPException 

@app.post("/login")
def login(username:str,password:str):
    token = create_access_token({"sub":username})
    return {
        "access_token":token,
        "token_type":"bearer",
    }


from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


security = HTTPBearer() 
def verify_token(credentials:HTTPAuthorizationCredentials=Depends(security)):
    token = credentials.credentials 
    print(token)
    try :
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        print(payload)
        return payload 
    
    except :
        raise HTTPException(status_code=401,detail="Invalid token")



@app.get("/protected/")
def protected_route(user=Depends(verify_token)):
    return {
        "message":"access granted",
        "user":user
    }




# * dependecies revision start krte hai 

# * function based dependecies 

# async def get_book(ght:int):
#     return {"ght":ght}


# async def items(lo:int,high:int,skip:int,it:Annotated[dict,Depends(get_book)]):
#     return {"lo":lo,"high":high,"skip":skip,"it":it}


# @app.get("/items/")    

# async def get_items(items:Annotated[dict,Depends(items)]):
#     return items 


from fastapi import  Request
# @app.middleware("http")
# async def get_data(request:Request,call_next):
#     print("hello world , how are you guys ")
#     response = await call_next(request)
#     response.headers["key"]="Aadarsh"
#     return response 


# # * class based dependencies 

# class Item:
#     def __init__(self,lo:int,hi:int,name:str):
#         self.lo=lo 
#         self.hi=hi 
#         self.name=name 





# @app.get("/items/")
# async def get_items(items:Annotated[Item,Depends(Item)]):
#     return items 



# from fastapi.middleware.cors import CORSMiddleware

# # Create FastAPI app
# app = FastAPI()

# # Add CORS middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://127.0.0.1:55000"], 
#     allow_credentials=True,
#     allow_methods=["post"], 
#     allow_headers=["*"], 
# )

# # Define a route
# @app.get("/")
# def home():
#     return {"message": "CORS enabled!"}


  


