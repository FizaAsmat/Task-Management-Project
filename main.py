from fastapi import FastAPI
from routes import user,task,project
from database import engine,Base

Base.metadata.create_all(bind=engine)
app=FastAPI(title="Task Management API")

@app.get("/")
def root():
    return{"message":"Fast API task management app is running."}

app.include_router(user.router,prefix="/users",tags=["users"])
app.include_router(task.router,prefix="/tasks",tags=["tasks"])
app.include_router(project.router,prefix="/project",tags=["project"])