from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models.user import User, RoleEnum
from passlib.hash import bcrypt  # <- directly

Base.metadata.create_all(bind=engine)

def create_admin(email: str, password: str):
    db: Session = SessionLocal()
    try:
        hashed_password = bcrypt.hash(password[:72])  # truncate to 72 chars
        admin_user = User(
            email=email,
            password=hashed_password,
            full_name="Admin",
            role=RoleEnum.admin
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        print(f"Admin created with email: {admin_user.email} and id: {admin_user.id}")
    except Exception as e:
        print("Error:", e)
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin("admin@gmail.com", "adminpassword123")
