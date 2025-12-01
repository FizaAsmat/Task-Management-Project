import enum
from sqlalchemy import Enum, Integer, String, DateTime,func,Column
from sqlalchemy.orm import relationship

from database import Base

class RoleEnum(str,enum.Enum):
    user='user'
    manager='manager'
    admin='admin'

class User(Base):
    __tablename__='users'

    id=Column(Integer,primary_key=True,index=True)
    email=Column(String, unique=True,nullable=False,index=True)
    password=Column(String,nullable=False)
    full_name=Column(String,nullable=True)
    role=Column(Enum(RoleEnum),nullable=False, default=RoleEnum.user)
    created_at=Column(DateTime(timezone=True),server_default=func.now())

    task=relationship("Task",back_populates="user")
    project=relationship("Project",back_populates="user")
