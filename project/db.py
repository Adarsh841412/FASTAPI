from sqlalchemy import create_engine 
from .models import Base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:developer@localhost:5432/ORM"
engine = create_engine(DATABASE_URL,echo=True)


def create_tables():
    Base.metadata.create_all(engine)


SessionLocal = sessionmaker(bind=engine)
def get_db():
    db = SessionLocal() 
    try :
        yield db 
    finally:
        db.close() 
            
