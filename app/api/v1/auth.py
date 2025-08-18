from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user import User
from app.schemas.user import UserCreate, UserOut, Token
from app.core.security import get_password_hash, verify_password, create_access_token
from app.db.session import get_db
from datetime import timedelta
from app.core.logging import create_log

router = APIRouter()

@router.post("/signup", response_model=UserOut)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pw = get_password_hash(user_in.password)
    new_user = User(
        email=user_in.email,
        hashed_password=hashed_pw,
        full_name=user_in.full_name,
        is_active=False
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    create_log(db, new_user.id, "SIGNUP")

    return new_user

# @router.post("/login", response_model=Token)
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     user = db.query(User).filter(User.email == form_data.username).first()
#     if not user or not verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=400, detail="Invalid credentials")
#     if not user.is_active:
#         raise HTTPException(status_code=403, detail="Account not approved yet")

#     create_log(db, user.id, "LOGIN")

#     access_token = create_access_token(
#         data={"sub": str(user.id)},  # ensure it's a string for JWT
#         expires_delta=timedelta(minutes=60)
#     )
#     return {"access_token": access_token, "token_type": "bearer"}

from fastapi.responses import RedirectResponse
from fastapi import Form

@router.post("/login-form")
def login_form(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == username).first()
    if not user or not verify_password(password, user.hashed_password):
        return RedirectResponse(url="/login.html?error=Invalid credentials", status_code=303)
    if not user.is_active:
        return RedirectResponse(url="/login.html?error=Account not approved yet", status_code=303)

    create_log(db, user.id, "LOGIN")

    # If valid, go to home
    return RedirectResponse(url="/home.html", status_code=303)
