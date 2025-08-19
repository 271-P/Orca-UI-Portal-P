from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
import pandas as pd
from fastapi.responses import JSONResponse

from app.db.session import get_db
from app.models.user import User
from app.models.log import UserLog
from app.core.security import get_password_hash
from app.core.logging import create_log
from app.api import deps

router = APIRouter()

# Dashboard Data
@router.get("/dashboard")
def dashboard_data(db: Session = Depends(get_db), current_admin: User = Depends(deps.admin_required)):
    total_recruiters = db.query(User).filter(User.is_active==True).count()
    pending_approvals = db.query(User).filter(User.is_active==False).count()
    total_uploads = db.query(User).count()  # adjust if needed

    pending_users = db.query(User).filter(User.is_active==False).all()
    active_recruiters_list = db.query(User).filter(User.is_active==True).all()
    user_logs = db.query(UserLog).all()

    logs_list = [
        {
            "user": log.user_id,
            "action": log.action,
            "timestamp": log.timestamp
        }
        for log in user_logs
    ]

    return {
        "totalRecruiters": total_recruiters,
        "pendingApprovals": pending_approvals,
        "totalUploads": total_uploads,
        "pendingUsers": [{"id": u.id, "email": u.email, "name": u.full_name} for u in pending_users],
        "activeRecruitersList": [{"id": u.id, "email": u.email, "name": u.full_name, "status": "online"} for u in active_recruiters_list],
        "userLogs": logs_list
    }

# Approve User
@router.post("/approve-user/{user_id}")
def approve_user(user_id: int, db: Session = Depends(get_db), current_admin: User = Depends(deps.admin_required)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "User not found"}
    user.is_active = True
    db.commit()
    create_log(db, user.id, "APPROVED")
    return {"message": f"User {user.email} approved"}

# Reject User
@router.post("/reject-user/{user_id}")
def reject_user(user_id: int, db: Session = Depends(get_db), current_admin: User = Depends(deps.admin_required)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "User not found"}
    db.delete(user)
    db.commit()
    create_log(db, user_id, "REJECTED")
    return {"message": f"User {user.email} rejected"}

# Upload CSV
@router.post("/upload")
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db), current_admin: User = Depends(deps.admin_required)):
    df = pd.read_csv(file.file)
    for _, row in df.iterrows():
        user = User(
            email=row['email'],
            full_name=row['full_name'],
            hashed_password=get_password_hash(row['password']),
            is_active=True
        )
        db.add(user)
        db.commit()
        create_log(db, user.id, "CSV_UPLOAD")
    return {"message": "File uploaded successfully", "rows": len(df)}
