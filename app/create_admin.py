import sys
from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

def create_admin(email, password, full_name):
    db = SessionLocal()

    # Check if user already exists
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        print("❌ User with this email already exists.")
        return

    hashed_pw = get_password_hash(password)

    admin_user = User(
        full_name=full_name,
        email=email,
        hashed_password=hashed_pw,
        role="admin",
        is_active=True
    )

    db.add(admin_user)
    db.commit()
    db.refresh(admin_user)

    print(f"✅ Admin created successfully with ID: {admin_user.id}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python create_admin.py <email> <password> <full_name>")
        sys.exit(1)

    email = sys.argv[1]
    password = sys.argv[2]
    full_name = sys.argv[3]

    create_admin(email, password, full_name)