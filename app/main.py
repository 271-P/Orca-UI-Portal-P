from fastapi import FastAPI
from app.core.settings import settings
from app.api.v1.router import api_router
from app.api.v1 import auth

def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)
    app.include_router(api_router, prefix=settings.API_PREFIX)
    app.include_router(auth.router)
    return app

app = create_app()
