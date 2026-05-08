from fastapi import FastAPI
from app.core.db import init_db
from app.api.auth import router as auth_router

app = FastAPI(title="SylLab Final Project")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(auth_router)

@app.get("/health")
def health():
    return {"status": "alive"}