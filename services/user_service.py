from models.user import User,RoleEnum
from schemas.user import UserLogin,UserRegister
from utils import decode_access_token,hash_password,verify_password
from database import get_db
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer,HTTPBearer,HTTPAuthorizationCredentials

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")
bearer_scheme=HTTPBearer()

class UserService:
    @staticmethod
    def create_user(db:Session,data:UserRegister):
        existing_user=db.query(User).filter(User.email==data.email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        hashed_pw=hash_password(data.password)
        user=User(
            full_name=data.full_name,
            email=data.email,
            password=hashed_pw,
            role="user"
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def authenticate_user(db:Session,data:UserLogin):
        user=db.query(User).filter(User.email==data.email).first()
        if not user:
            raise HTTPException(status_code=404,detail="User not found")
        if not verify_password(data.password, user.password):  # <-- pass the actual hashed password
            raise HTTPException(status_code=401,detail="Invalid Credentials")
        return user

    @staticmethod
    def create_manager(db: Session, data: UserRegister, admin_user):
        # Ensure caller is admin
        if admin_user.role != RoleEnum.admin:
            raise HTTPException(
                status_code=403,
                detail="Only admin can create a manager"
            )

        # Email must be unique
        existing_user = db.query(User).filter(User.email == data.email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        # Hash password
        hashed_pw = hash_password(data.password)

        # Force role=manager (Do NOT trust request body)
        user = User(
            full_name=data.full_name,
            email=data.email,
            password=hashed_pw,
            role=RoleEnum.manager
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def get_all_users(db: Session):
        return db.query(User).all()

    @staticmethod
    def get_current_user(
            credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
            db: Session = Depends(get_db)
    ):
        token = credentials.credentials
        payload = decode_access_token(token)

        if not payload or "user_id" not in payload:
            raise HTTPException(status_code=401, detail="invalid token")

        user = db.query(User).filter(User.id == payload["user_id"]).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        if "role" in payload:
            user.role = RoleEnum(payload["role"])  # convert string to Enum

        return user

    @staticmethod
    def require_admin(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
        db: Session = Depends(get_db)
    ):
        token = credentials.credentials
        payload = decode_access_token(token)

        if not payload or "user_id" not in payload:
            raise HTTPException(status_code=401, detail="invalid token")

        user = db.query(User).filter(User.id == payload["user_id"]).first()

        if not user or user.role != RoleEnum.admin:
            raise HTTPException(status_code=403, detail="admin privileges required")

        return user

    @staticmethod
    def require_manager(user=Depends(get_current_user)):
        if user.role!=RoleEnum.manager:
            raise HTTPException(status_code=403,detail="Manager Privileges required")
        return user

    @staticmethod
    def require_user(user=Depends(get_current_user)):
        if user.role!=RoleEnum.user:
            raise HTTPException(status_code=403,detail="Users only")
        return user
