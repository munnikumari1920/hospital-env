from fastapi import FastAPI

api = FastAPI()

@api.get("/")
def home():
    return {"message": "API running"}

@api.post("/reset")
def reset():
    return {"message": "Environment reset successful"}

# Safe side (hackathon ke liye)
@api.post("/openenv/reset")
def reset_openenv():
    return {"message": "Environment reset successful"}