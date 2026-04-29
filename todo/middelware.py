from fastapi import FastAPI,Body,status,Request,Response
import time 
from starlette.middleware.base import BaseHTTPMiddleware


async def process_time(request:Request,call_next):
     start_time = time.perf_counter()
     response = await call_next(request)
     end_time = time.perf_counter()-start_time 
     response.headers['X-processing_time']=str(end_time )
     return response 


# # * using middelware to get which route hit 
# class MyMiddleware(BaseHTTPMiddleware):    
#     async def dispatch(self,request:Request,call_next):
#      print("afdkhfdjksdafs")
#      start_time = time.perf_counter()
#      response = await call_next(request)
#      end_time = time.perf_counter()-start_time 
#      response.headers['X-processing_time']=str(end_time )
#      return response 



class DetectApiEndPoint(BaseHTTPMiddleware):
     
     async def dispatch(self,request:Request,call_next):
          response = await call_next(request)
          print(request.cookies)
          print()
          print(request.method)
          print()
          print(request.path_params)
          print()
          print(request.headers)
          return response