from fastapi import APIRouter ,FastAPI
from routes.user import router 


app = FastAPI() 

app.include_router(router,prefix="/users",tags=["users"])
