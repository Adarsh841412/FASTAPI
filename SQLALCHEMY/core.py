from sqlalchemy import Table, Column, Integer, String, MetaData
from fastapi import FastAPI
metadata = MetaData() 
app = FastAPI()


users = Table('users',metadata,
            Column('id',Integer,primary_key=True),
            Column('name',String,unique=True),
            Column("fullname",String,unique=True), 
             
)

# * creating connection 

from sqlalchemy import create_engine 
engine = create_engine('postgresql://postgres:developer@localhost:5432/core')

# * creating table in db 
metadata.create_all(engine)



def handleCore():
    
    # * insert data 

    from sqlalchemy import insert 

    # stmt = insert(users).values(name='ed',fullname="Ed Jones")
    # stmt = insert(users).values(name="ah",fullname="Adarsh Dubey")
    # with engine.connect() as conn:
    #     result = conn.execute(stmt)
    #     conn.commit() 
    print(users.c)
    # * update data 

    from sqlalchemy import update 

    # user1 = update(users).where(users.c.name=="ad").values(fullname="arvind dubey")
    # with engine.connect() as conn:
    #     result = conn.execute(user1)
    #     conn.commit()

    # * get data 
    from sqlalchemy import select
    # user = select(users).where(users.c.fullname=="arvind dubey")

    # with engine.connect() as conn :
    #     result = conn.execute(user)
        
    #     #* a use fetchaall or use loop 
    #     data = result.fetchall() 
    #     print(data)
    #     conn.commit() 

    
    # # # * deleting data 

    # from sqlalchemy import Delete 
    # stmt = Delete(users) .where(users.c.name=="ed")
    # with engine.connect() as conn:
    #   conn.execute(stmt)
    #   conn.commit() 
     

   

# handleCore() 



