from typing import List

from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.task_service import TaskService
from models.user import User
from services.user_service import UserService
from schemas.task import TaskCreate,TaskResponse,TaskStatusUpdate

router=APIRouter()

@router.post("/create-task",response_model=TaskResponse)
def create_task(data:TaskCreate,
                db:Session=Depends(get_db),
                user: User = Depends(UserService.get_current_user)  # <-- get the logged-in user
                ):
    return TaskService.create_task(db,user,data)

@router.get("/get-tasks",response_model=List[TaskResponse])
def get_tasks(
        admin=Depends(UserService.require_admin),
        db: Session=Depends(get_db)
):
    return TaskService.admin_get_all_tasks(db,admin)

@router.get("/get-manager-tasks",response_model=List[TaskResponse])
def get_manager_tasks(
        manager=Depends(UserService.require_manager),
        db: Session=Depends(get_db)
):
    return TaskService.get_all_tasks_managed_by_manager(db,manager)


@router.get("/get-project-tasks",response_model=List[TaskResponse])
def get_project_tasks(
        project_id=int,
        manager=Depends(UserService.require_manager),
        db: Session=Depends(get_db)
):
    return TaskService.get_tasks_in_project_for_manager(db,manager,project_id)

@router.get("/get-assigned-tasks",response_model=List[TaskResponse])
def get_assigned_tasks(
        db:Session=Depends(get_db),
        user=Depends(UserService.get_current_user)
):
    return TaskService.get_assigned_tasks(db,user)

@router.put("/{task_id}/status")
def update_task_status(
    task_id: int,
    payload: TaskStatusUpdate,
    db: Session = Depends(get_db),
    user=Depends(UserService.get_current_user)
):
    """
    Update the status of a task.
    - Users: only tasks assigned to them
    - Managers: tasks in projects they manage
    - Admins: any task
    """
    return TaskService.update_task_status(db, user, task_id, payload.status)