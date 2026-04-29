from jose import jwt 
from datetime import datetime,timedelta 
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import HTTPException


SECRET_KEY = 'mysecretkey'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRES_MINUTES = 30 

fake_user ={
    "username":"adarsh",
    "password":"1234"
}


def create_access_token(data:dict):
    to_encode = data.copy() 
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    to_encode.update({'exp':expire})

# *  encoding of jwt
    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token 



# *verify token 
security = HTTPBearer()
def verify_token(credentials:HTTPAuthorizationCredentials=Depends(security)):
    token = credentials.credentials 
    try :
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload 
    except:
       raise HTTPException(status_code=401,detail="invalid token")

