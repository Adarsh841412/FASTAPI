from fastapi import FastAPI
from router.user import user_router

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Todo API is running"}


app.include_router(user_router,prefix="/users")