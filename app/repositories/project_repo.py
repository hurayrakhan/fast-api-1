from typing import List, Optional
from sqlmodel import Session, select
from app.models.project import Project, ProjectCreate, ProjectUpdate

def create_project(session: Session, project: ProjectCreate) -> Project:
    db_project = Project.from_orm(project)
    session.add(db_project)
    session.commit()
    session.refresh(db_project)
    return db_project

def get_project(session: Session, project_id: int) -> Optional[Project]:
    return session.get(Project, project_id)

def get_projects(session: Session, offset: int = 0, limit: int = 100) -> List[Project]:
    return session.exec(select(Project).offset(offset).limit(limit)).all()

def update_project(session: Session, project_id: int, project_update: ProjectUpdate) -> Optional[Project]:
    db_project = session.get(Project, project_id)
    if not db_project:
        return None
    project_data = project_update.dict(exclude_unset=True)
    for key, value in project_data.items():
        setattr(db_project, key, value)
    session.add(db_project)
    session.commit()
    session.refresh(db_project)
    return db_project

def delete_project(session: Session, project_id: int) -> bool:
    db_project = session.get(Project, project_id)
    if not db_project:
        return False
    session.delete(db_project)
    session.commit()
    return True
