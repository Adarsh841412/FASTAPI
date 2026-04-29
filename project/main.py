from fastapi import FastAPI
from .db import create_tables
from .routes import user
app = FastAPI()
app.include_router(user.router,prefix="/users")


@app.on_event("startup")
def startup():
    create_tables()