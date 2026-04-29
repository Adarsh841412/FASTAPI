from fastapi import FastAPI ,Cookie,Query,Header
from datetime import datetime, time, timedelta
from typing import Annotated
from uuid import UUID

from fastapi import Body, FastAPI
app = FastAPI() 


# @app.put("/query/{item_id}")

# async def query_par(
#     item_id:UUID,
#     start_datetime:Annotated[datetime,Body()],
#     end_datetime:Annotated[datetime,Body()],
#     process_after:Annotated[timedelta,Body()],
#     repeat_at:Annotated[time | None,Body()]=None,
# ):
#     start_process = start_datetime + process_after
#     duration = end_datetime - start_process

#     return {
#         "item_id": item_id,
#         "start_datetime": start_datetime,
#         "end_datetime": end_datetime,
#         "process_after": process_after,
#         "repeat_at": repeat_at,
#         "start_process": start_process,
#         "duration": duration,
#     }



app = FastAPI() 
# @app.get("/items/") 
# async def read_items(ads_id: Annotated[str | None, Cookie()] = None): 
#          return {"ads_id": ads_id}


@app.get("/header/")
async def check_header(q:Annotated[list[str]|None ,Query()]):
        return q
@app.get("/items/")
async def read_items(x_token: Annotated[list[str] | None, Header()] = None):
    return {"X-Token values": x_token}