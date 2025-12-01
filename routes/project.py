from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.project import ProjectCreate, ProjectResponse
from services.project_service import ProjectService
from models.user import User
from services.user_service import UserService

router = APIRouter(prefix="/project", tags=["project"])


# -------------------------------
# 1. Create Project (MANAGER ONLY)
# -------------------------------
@router.post("/project/", response_model=ProjectResponse)
def create_project_route(
        data: ProjectCreate,
        user: User = Depends(UserService.require_manager),
        db: Session = Depends(get_db)
):
    return ProjectService.create_project(db, user, data)

# --------------------------------------
# 2. Get Projects Created By the Manager
# --------------------------------------
@router.get("/my-projects", response_model=list[ProjectResponse])
def get_manager_projects(
    db: Session = Depends(get_db),
    user: User = Depends(UserService.get_current_user)
):
    projects = ProjectService.get_projects(db, user)
    return projects


# --------------------------------------
# 3. Get All Projects (ADMIN ONLY)
# --------------------------------------
@router.get("/", response_model=list[ProjectResponse])
def get_all_projects(
    db: Session = Depends(get_db),
    user: User = Depends(UserService.get_current_user)
):
    projects = ProjectService.get_all_projects(db, user)
    return projects
