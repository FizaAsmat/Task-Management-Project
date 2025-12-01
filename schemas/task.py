from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional

class TaskStatus(str,Enum):
    pending="pending"
    in_progress="in_progress"
    completed="completed"
    archived="archived"

class TaskPriority(str,Enum):
    low="low"
    medium="medium"
    high="high"

class TaskCreate(BaseModel):
    title:str
    description:str
    project_id:int
    assigned_to:int
    status:TaskStatus=TaskStatus.pending
    priority:TaskPriority
    due_date:datetime

class TaskStatusUpdate(BaseModel):
    status: str

class TaskResponse(BaseModel):
    id:int
    title:str
    description:str
    project_id:int
    assigned_to:int
    status:TaskStatus
    priority:TaskPriority
    due_date:datetime
    created_at:datetime
    updated_at:datetime

    model_config = {
        "from-attributes": True
    }
