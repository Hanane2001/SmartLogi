from fastapi import FastAPI
from app.core.config import settings
from app.api.router import router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="smartlogi - delevery management system api"
)

app.include_router(router)
@app.get("/", tags=["Root"])
def root():
    return {
        "message": "welcome to smartlogi api"
    }