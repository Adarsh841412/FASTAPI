from fastapi import FastAPI
from routers.user import user_router
app = FastAPI(title="Todo App")


@app.get("/")
def read_root():
    return {"message": "Todo API is running"}



# app.include_router(user_router,prefix="/users")