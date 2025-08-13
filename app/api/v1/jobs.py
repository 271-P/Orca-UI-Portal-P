from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import DBSession
from app.models.job import JobDescription
from app.schemas.job import JobCreate, JobOut

router = APIRouter(prefix="/jobs", tags=["jobs"])

@router.post("", response_model=JobOut, status_code=201)
def create_job(payload: JobCreate, db: DBSession):
    obj = JobDescription(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/{job_id}", response_model=JobOut)
def get_job(job_id: int, db: DBSession):
    obj = db.get(JobDescription, job_id)
    if not obj:
        raise HTTPException(404, "Job not found")
    return obj
