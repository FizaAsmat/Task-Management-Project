from typing import List

from fastapi import APIRouter, Depends,HTTPException
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from sqlalchemy.orm import Session
from database import get_db
from services.user_service import UserService
from schemas.user import UserLogin,UserRegister,UserResponse
from utils import create_access_token
from models.user import User

router=APIRouter()

security=HTTPBearer()

@router.post("/register",response_model=UserResponse)
def register_user(data:UserRegister,db:Session = Depends(get_db)):
    return UserService.create_user(db,data)

@router.post("/login")
def login_user(data:UserLogin,db:Session =Depends(get_db)):
    user=UserService.authenticate_user(db,data)

    token=create_access_token({
        "user_id":user.id,
        "role":user.role.value
    })
    return {"access_token":token,"token_type":"bearer","role":user.role.value}

@router.get("/get-users", response_model=List[UserResponse])
def get_all_users(
        admin=Depends(UserService.require_admin),
        db: Session=Depends(get_db)
):
    return UserService.get_all_users(db)

@router.post("/create-manager", response_model=UserResponse)
def create_manager(
    data: UserRegister,
    admin: User = Depends(UserService.require_admin),
    db: Session = Depends(get_db)
):
    return UserService.create_manager(db, data,admin)
