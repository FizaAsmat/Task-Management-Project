from fastapi import HTTPException
from schemas.project import ProjectCreate,ProjectResponse
from models.project import Project
from sqlalchemy.orm import Session
from models.user import User,RoleEnum

class ProjectService:
    @staticmethod
    def create_project(db: Session, user: User, data: ProjectCreate):
        if user.role != RoleEnum.manager:
            raise HTTPException(
                status_code=403,
                detail="Only managers can create a project"
            )

        existing_project = db.query(Project).filter(
            Project.name == data.name,
            Project.manager_id == user.id,
        ).first()

        if existing_project:
            raise HTTPException(status_code=400, detail="Project already exists")

        project = Project(
            name=data.name,
            description=data.description,
            manager_id=user.id,
            status=data.status,
        )
        db.add(project)  # use db instead of data
        db.commit()
        db.refresh(project)

        return project

    @staticmethod
    def get_projects(db:Session,user:User):
        if user.role != RoleEnum.manager:
            raise HTTPException(
                status_code=403,
                detail="Only managers can create a project"
            )
        projects=db.query(Project).filter(
            Project.manager_id==user.id
        ).all()

        return projects

    @staticmethod
    def get_all_projects(db: Session, user: User):
        # Only admins can access this
        if user.role != RoleEnum.admin:
            raise HTTPException(
                status_code=403,
                detail="Only admins can view all projects"
            )

        projects = db.query(Project).all()
        return projects
