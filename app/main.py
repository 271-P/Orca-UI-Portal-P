from fastapi import FastAPI
from app.core.settings import settings
from app.api.v1.router import api_router

def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)
    app.include_router(api_router, prefix=settings.API_PREFIX)
    return app

app = create_app()
