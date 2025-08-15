from fastapi import FastAPI
from app.core.settings import settings
from app.api.v1.router import api_router
from app.api.v1 import auth

def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME)

    app.mount("/static", StaticFiles(directory="static"), name="static")

    templates = Jinja2Templates(directory="templates")

    @app.get("/login", response_class=HTMLResponse)
    async def login_page(request: Request):
        return templates.TemplateResponse("login.html", {"request": request})

    @app.get("/signup", response_class=HTMLResponse)
    async def signup_page(request: Request):
        return templates.TemplateResponse("signup.html", {"request": request})


    app.include_router(api_router, prefix=settings.API_PREFIX)
    app.include_router(auth.router)
    return app

app = create_app()
