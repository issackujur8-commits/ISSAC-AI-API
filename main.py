
from fastapi import FastAPI

app = FastAPI(
    title="ISSAC AI API",
    description="Official ISSAC AI public API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "ISSAC AI API",
        "status": "online",
        "message": "Welcome to ISSAC AI API"
    }

@app.get("/api/status")
def status():
    return {
        "status": "active",
        "version": "1.0.0"
    }
