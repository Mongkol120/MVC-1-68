from fastapi import FastAPI
from app.database import init_db

# Initial fastapi app
app = FastAPI()

@app.on_event("startup")
async def on_startup():
    await init_db()

@app.get("/")
async def root():
    return {"message": "Welcome to mvc exit exam project."}