from sqlalchemy.orm import sessionmaker


from sqlalchemy import create_engine 
DATABASE_URL = "postgresql://postgres:developer@localhost:5432/mydb12"
engine = create_engine(DATABASE_URL,echo=True)
sessionLocal = sessionmaker(bind=engine) 


def get_db():
    db = sessionLocal() 
    try:
       yield db 
    finally:
      db.close() 



