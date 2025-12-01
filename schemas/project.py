from datetime import datetime
from pydantic import BaseModel
from enum import Enum
from typing import Optional

class ProjectStatus(str,Enum):
    active="active"
    inactive="inactive"

class ProjectCreate(BaseModel):
    name:str
    description:Optional[str]=None
    manager_id:int
    status: ProjectStatus=ProjectStatus.inactive

class ProjectResponse(BaseModel):
    id:int
    name:str
    description:Optional[str]
    manager_id:int
    status:ProjectStatus
    created_at:datetime
    updated_at:datetime

    model_config = {
        "from-attributes": True
    }