from fastapi import FastAPI, APIRouter
from app.routers import documents

app = FastAPI(title = "AI Knowledge Assistant")

app.include_router(documents.router)

@app.get("/health", status_code=200)
def get_health():
    return {"status": "ok"}

