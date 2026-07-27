from fastapi import FastAPI

from app.config import get_settings
from app.routers import products_router

settings = get_settings()

app = FastAPI(title=settings.app_title)
app.include_router(products_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
