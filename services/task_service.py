from sqlalchemy.orm import Session
from schemas.task import TaskCreate
from models.task import Task
from fastapi import HTTPException
from models.user import User,RoleEnum
from models.project import Project

class TaskService:
    @staticmethod
    def create_task(db:Session, user:User,data:TaskCreate):
        if user.role!=RoleEnum.manager:
            raise HTTPException(
                status_code=403,
                detail="Only managers can create a project"
            )
        existing_task=db.query(Task).filter(
            Task.title==data.title,
            Task.project_id==data.project_id
        ).first()

        if existing_task:
            return HTTPException(status_code=400,detail="Project already exists")

        task=Task(
            title=data.title,
            description=data.description,
            project_id=data.project_id,
            assigned_to=data.assigned_to,
            status=data.status,
            priority=data.priority,
            due_date=data.due_date
        )
        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    @staticmethod
    def get_tasks_in_project_for_manager(db: Session, user: User, project_id: int):
        if user.role != RoleEnum.manager:
            raise HTTPException(status_code=403, detail="Only managers allowed")

        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")

        if project.manager_id != user.id:
            raise HTTPException(
                status_code=403,
                detail="You can only view tasks of projects you created"
            )

        tasks = db.query(Task).filter(Task.project_id == project_id).all()
        return tasks

    @staticmethod
    def get_all_tasks_managed_by_manager(db: Session, user: User):
        if user.role != RoleEnum.manager:
            raise HTTPException(status_code=403, detail="Only managers allowed")

        tasks = (
            db.query(Task)
            .join(Project, Task.project_id == Project.id)
            .filter(Project.manager_id == user.id)
            .all()
        )

        return tasks

    @staticmethod #user getting all the tasks assigned to him
    def get_assigned_tasks(db:Session,user:User):
        tasks=db.query(Task).filter(Task.assigned_to==user.id).all()
        return tasks

    @staticmethod
    def admin_get_all_tasks(db: Session, user: User):
        if user.role != RoleEnum.admin:
            raise HTTPException(
                status_code=403,
                detail="Only admins can access all tasks"
            )

        return db.query(Task).all()

    @staticmethod
    def update_task_status(db:Session, user: User, task_id: int, new_status: str):

        # 1. Get task
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            raise HTTPException(404, "Task not found")

        # 2. Get related project
        project = db.query(Project).filter(Project.id == task.project_id).first()

        # Permission rules:
        if user.role == RoleEnum.user:
            # Users can update only tasks assigned to them
            if task.assigned_to != user.id:
                raise HTTPException(403, "You can update only your assigned tasks")

        elif user.role == RoleEnum.manager:
            # Managers can update tasks only in their own projects
            if project.manager_id != user.id:
                raise HTTPException(403, "You can update tasks only in projects you manage")

        elif user.role == RoleEnum.admin:
            # Admin has full access
            pass

        else:
            raise HTTPException(403, "Unknown role")

        # 3. Validate status
        valid_statuses = ["pending", "in_progress", "completed", "archived"]
        if new_status not in valid_statuses:
            raise HTTPException(400, "Invalid status")

        # 4. Save
        task.status = new_status
        db.commit()
        db.refresh(task)

        return task