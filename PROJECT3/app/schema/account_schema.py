from pydantic import BaseModel, EmailStr, Field,field_validator
from typing import Optional,List
import re 
from schema.todo_schema import TodoCreate

class AccountSchema(BaseModel):
    username:str = Field(min_length=4,max_length=10)
    email:EmailStr 
    password:str
    todos:List[TodoCreate]
    @field_validator("password")
    @classmethod
    def validate_password(cls,value):
        if len(value)<8:
            raise  ValueError("password should be atleast 8  characters ")
        
        if not re.search(r"[A-Z]",value):
            raise ValueError("Password should contain ateast one uppercase ")
        
        if not re.search(r"[a-z]",value):
            raise ValueError("password should contain ateast one lower case alphabet")
        
        if not re.search(r"[0-9]",value):
            raise ValueError("password must contain atleat on digits ")
        return value 
    

class LoginSchema(BaseModel):
     email:EmailStr 
     password:str
     @field_validator("password")
     def validate_password(cls,value):
        if len(value)<8:
            raise  ValueError("password should be atleast 8  characters ")
        
        if not re.search(r"[A-Z]",value):
            raise ValueError("Password should contain ateast one uppercase ")
        
        if not re.search(r"[a-z]",value):
            raise ValueError("password should contain ateast one lower case alphabet")
        
        if not re.search(r"[0-9]",value):
            raise ValueError("password must contain atleat on digits ")
        return value 
        
        
class UpdateSchema(BaseModel):
    email:EmailStr

         
