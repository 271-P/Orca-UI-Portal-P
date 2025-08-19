from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import get_password_hash, verify_password
from app.db.session import get_db
from app.core.logging import create_log

router = APIRouter()

# ----------------- LOGIN -----------------
@router.post("/login-form")
def login_form(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == username).first()
    
    if not user:
        print(f"Login failed: user {username} not found")
        return RedirectResponse(url="/login.html?error=Invalid credentials", status_code=303)
    
    if not verify_password(password, user.hashed_password):
        print(f"Login failed: password mismatch for user {username}")
        return RedirectResponse(url="/login.html?error=Invalid credentials", status_code=303)
    
    if not user.is_active:
        return RedirectResponse(url="/login.html?error=Account not approved yet", status_code=303)
    
    create_log(db, user.id, "LOGIN")
    print(f"Login success: user {username}")
    return RedirectResponse(url="/admin_dashboard.html?login=success", status_code=303)


# ----------------- SIGNUP -----------------
@router.post("/signup-form")
def signup_form(
    full_name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == email).first()
    if user:
        return RedirectResponse(url="/login.html?error=Email already registered", status_code=303)
    
    hashed_pw = get_password_hash(password)
    new_user = User(
        full_name=full_name,
        email=email,
        hashed_password=hashed_pw,
        is_active=False  # account inactive until approved
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    create_log(db, new_user.id, "SIGNUP")

    # Redirect to login with signup success message
    return RedirectResponse(url="/login.html?signup=success", status_code=303)