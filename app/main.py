from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.core.settings import settings
from app.api.v1.router import api_router
from app.api.v1 import auth
from app.api.v1.admin import router as admin_router  # fixed admin router

def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)

    templates = Jinja2Templates(directory="templates")

    # Page routes
    @app.get("/splash.html", response_class=HTMLResponse)
    async def home_page(request: Request):
        return templates.TemplateResponse("splash.html", {"request": request})

    @app.get("/login", response_class=HTMLResponse)
    async def login_page(request: Request):
        return templates.TemplateResponse("login.html", {"request": request})

    @app.get("/signup", response_class=HTMLResponse)
    async def signup_page(request: Request):
        return templates.TemplateResponse("signup.html", {"request": request})

    @app.get("/admin_dashboard", response_class=HTMLResponse)
    async def admin_dashboard_page(request: Request):
        return templates.TemplateResponse("admin_dashboard.html", {"request": request})

    # Routers
    app.include_router(api_router, prefix=settings.API_PREFIX)
    app.include_router(auth.router)
    app.include_router(admin_router)  # fixed admin routes

    return app

app = create_app()