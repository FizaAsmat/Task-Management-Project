import enum
from sqlalchemy import Enum, Integer, String, DateTime, func, ForeignKey,Date,Column
from sqlalchemy.orm import relationship
from database import Base

class TaskStatus(str,enum.Enum):
    pending="pending"
    in_progress="in_progress"
    completed="completed"
    archived="archived"

class TaskPriority(str,enum.Enum):
    low="low"
    medium="medium"
    high="high"

class Task(Base):
    __tablename__='tasks'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    assigned_to=Column(Integer,ForeignKey("users.id"))
    status=Column(Enum(TaskStatus),default=TaskStatus.pending)
    priority=Column(Enum(TaskPriority))
    due_date=Column(Date)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user=relationship("User",back_populates="task")
    project=relationship("Project",back_populates="task")
