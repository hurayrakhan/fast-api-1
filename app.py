from fastapi import FastAPI
from app.database import create_db_and_tables
from app.controller import project_controller, task_controller

app = FastAPI(
    title="Task Management API",
    description="A simple API to manage projects and tasks built with FastAPI and SQLModel.",
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(project_controller.router)
app.include_router(task_controller.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to the Task Management API!",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/status")
def status():
    return {"status": "running"}
