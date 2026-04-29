from fastapi import BackgroundTasks 
import os
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # app folder
log_path = os.path.join(BASE_DIR, "log.txt")

def write_log(message: str):
    with open(log_path,mode="a") as log:
        log.write(message)
   
        