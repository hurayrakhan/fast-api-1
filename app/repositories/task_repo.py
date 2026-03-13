from typing import List, Optional
from sqlmodel import Session, select
from app.models.task import Task, TaskCreate, TaskUpdate

def create_task(session: Session, task: TaskCreate) -> Task:
    db_task = Task.from_orm(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

def get_task(session: Session, task_id: int) -> Optional[Task]:
    return session.get(Task, task_id)

def get_tasks(session: Session, project_id: Optional[int] = None, offset: int = 0, limit: int = 100) -> List[Task]:
    statement = select(Task)
    if project_id:
        statement = statement.where(Task.project_id == project_id)
    return session.exec(statement.offset(offset).limit(limit)).all()

def update_task(session: Session, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
    db_task = session.get(Task, task_id)
    if not db_task:
        return None
    task_data = task_update.dict(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

def delete_task(session: Session, task_id: int) -> bool:
    db_task = session.get(Task, task_id)
    if not db_task:
        return False
    session.delete(db_task)
    session.commit()
    return True
