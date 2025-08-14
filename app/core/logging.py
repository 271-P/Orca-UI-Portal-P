from sqlalchemy.orm import Session
from app.models.log import UserLog

def create_log(db: Session, user_id: int, action: str):
    log = UserLog(user_id=user_id, action=action)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log
