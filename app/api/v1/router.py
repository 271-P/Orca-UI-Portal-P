from fastapi import APIRouter
from app.api.v1 import clients, jobs, candidates

api_router = APIRouter()
api_router.include_router(clients.router)
api_router.include_router(jobs.router)
api_router.include_router(candidates.router)
