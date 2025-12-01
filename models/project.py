import enum
from sqlalchemy import Enum, Integer, String, DateTime, func, ForeignKey,Column
from sqlalchemy.orm import relationship
from database import Base

class ProjectStatus(str,enum.Enum):
    active="active"
    inactive="inactive"

class Project(Base):
    __tablename__='projects'

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    description=Column(String,nullable=False)
    manager_id=Column(Integer,ForeignKey("users.id"),unique=True,nullable=False)
    status=Column(Enum(ProjectStatus),default=ProjectStatus.inactive)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user=relationship("User",back_populates="project")
    task=relationship("Task",back_populates="project")
