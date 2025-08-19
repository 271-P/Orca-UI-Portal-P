from fastapi import APIRouter
from app.api.v1 import clients, jobs, candidates, auth, admin

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])


api_router.include_router(clients.router)
api_router.include_router(jobs.router)
api_router.include_router(candidates.router)