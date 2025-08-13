from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import DBSession
from app.models.client import Client
from app.schemas.client import ClientCreate, ClientOut

router = APIRouter(prefix="/clients", tags=["clients"])

@router.post("", response_model=ClientOut, status_code=201)
def create_client(payload: ClientCreate, db: DBSession):
    obj = Client(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/{client_id}", response_model=ClientOut)
def get_client(client_id: int, db: DBSession):
    obj = db.get(Client, client_id)
    if not obj:
        raise HTTPException(404, "Client not found")
    return obj
