from fastapi import FastAPI , BackgroundTasks 

app = FastAPI() 

def write_notification(email:str,message=""):
    with open("log.txt",mode="w") as email_file:
        content = f"notification for {email}: {message}"
        print(content)
        email_file.write(content)


@app.post("/send-notification/{email}")
async def send_notification(email:str,background_tasks:BackgroundTasks):
    background_tasks.add_task(write_notification,email,message="some notification")
    return {"message":"notifaction sent in the background"}



