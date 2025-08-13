from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import DBSession
from app.models.candidate import Candidate
from app.schemas.candidate import CandidateCreate, CandidateOut

router = APIRouter(prefix="/candidates", tags=["candidates"])

@router.post("", response_model=CandidateOut, status_code=201)
def create_candidate(payload: CandidateCreate, db: DBSession):
    obj = Candidate(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/{candidate_id}", response_model=CandidateOut)
def get_candidate(candidate_id: int, db: DBSession):
    obj = db.get(Candidate, candidate_id)
    if not obj:
        raise HTTPException(404, "Candidate not found")
    return obj
