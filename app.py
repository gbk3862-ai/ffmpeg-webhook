from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok", "service": "ffmpeg-webhook"}

@app.post("/webhook")
def webhook(payload: dict):
    return {"received": True, "data": payload}
  
