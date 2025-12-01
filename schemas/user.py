from datetime import datetime
from pydantic import BaseModel, EmailStr
from enum import Enum

class RoleEnum(str,Enum):
    admin="admin"
    manager="manager"
    user="user"

class UserRegister(BaseModel):
    email:EmailStr
    full_name:str
    password:str

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class UserOut(BaseModel):
    id:int
    email:EmailStr
    full_name:str
    role:RoleEnum

    model_config = {
        "from-attributes":True
    }

class UserResponse(BaseModel):
    id:int
    email:EmailStr
    full_name:str
    role:RoleEnum
    created_at:datetime

    model_config = {
        "from-attributes": True
    }