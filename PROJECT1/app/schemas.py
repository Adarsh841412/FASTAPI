from pydantic import BaseModel, EmailStr, Field,field_validator
from typing import Optional
import re 


class AccountCreate(BaseModel):
    username:str = Field(min_length=4,max_length=10)
    email:EmailStr 
    password:str

    @field_validator("password")
    @classmethod
    async def validate_password(cls,value):
        if len(value)<8:
            raise  ValueError("password should be atleast 8  characters ")
        
        if not re.search(r"[A-Z]",value):
            raise ValueError("Password should contain ateast one uppercase ")
        
        if not re.search(r"[a-z]",value):
            raise ValueError("password should contain ateast one lower case alphabet")
        
        if not re.search(r"[0-9]",value):
            raise ValueError("password must contain atleat on digits ")
        


class TodoCreate(BaseModel):
    title:str=Field(min_length=5,max_length=20)
    description:str = Field(min_length=20,max_length=100)