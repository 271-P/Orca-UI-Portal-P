from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.candidate import Candidate
from app.schemas.candidate import CandidateCreate, CandidateOut

from fastapi import UploadFile, File, Depends
import pandas as pd
import io

router = APIRouter(prefix="/candidates", tags=["candidates"])

@router.post("", response_model=CandidateOut, status_code=201)
def create_candidate(payload: CandidateCreate, db: get_db):
    obj = Candidate(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/{candidate_id}", response_model=CandidateOut)
def get_candidate(candidate_id: int, db: get_db):
    obj = db.get(Candidate, candidate_id)
    if not obj:
        raise HTTPException(404, "Candidate not found")
    return obj

@router.post("/upload-file")
async def upload_candidates(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not (file.filename.endswith(".csv") or file.filename.endswith(".xlsx")):
        raise HTTPException(status_code=400, detail="Only CSV or Excel files are allowed")

    contents = await file.read()
    if file.filename.endswith(".csv"):
        df = pd.read_csv(io.BytesIO(contents))
    else:
        df = pd.read_excel(io.BytesIO(contents))

    inserted = []
    for _, row in df.iterrows():
        data = row.to_dict()

        candidate = Candidate(
            full_name=data.get("full_name"),
            email=data.get("email"),
            phone_number=data.get("phone_number"),
            current_location=data.get("current_location"),
            total_experience=data.get("total_experience"),
            preferred_role=data.get("preferred_role"),
            qualification=data.get("qualification"),
            resume_link=data.get("resume_link"),
            parsed_resume_text=data.get("parsed_resume_text"),
            # is_active and created_at will auto-fill
        )
        db.add(candidate)
        inserted.append(candidate)

    db.commit()
    return {"message": f"{len(inserted)} candidates inserted successfully"}