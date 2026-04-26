from __future__ import annotations
from datetime import datetime, timezone
from typing import Optional, Dict
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func

import models, schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Projects ──────────────────────────────────────────────────────────

@app.get("/projects", response_model=list[schemas.ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    projects = db.query(models.Project).order_by(models.Project.created_at.desc()).all()
    result = []
    for p in projects:
        task_count = db.query(func.count(models.Task.id)).filter(models.Task.project_id == p.id).scalar()
        result.append(schemas.ProjectOut(id=p.id, name=p.name, created_at=p.created_at, task_count=task_count))
    return result


@app.post("/projects", response_model=schemas.ProjectOut, status_code=201)
def create_project(body: schemas.ProjectCreate, db: Session = Depends(get_db)):
    project = models.Project(name=body.name)
    db.add(project)
    db.commit()
    db.refresh(project)
    return schemas.ProjectOut(id=project.id, name=project.name, created_at=project.created_at, task_count=0)


@app.put("/projects/{project_id}", response_model=schemas.ProjectOut)
def update_project(project_id: int, body: schemas.ProjectUpdate, db: Session = Depends(get_db)):
    project = db.get(models.Project, project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    if body.name is not None:
        project.name = body.name
    db.commit()
    db.refresh(project)
    task_count = db.query(func.count(models.Task.id)).filter(models.Task.project_id == project.id).scalar()
    return schemas.ProjectOut(id=project.id, name=project.name, created_at=project.created_at, task_count=task_count)


@app.delete("/projects/{project_id}", status_code=204)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = db.get(models.Project, project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    db.delete(project)
    db.commit()


# ── Tasks ─────────────────────────────────────────────────────────────

@app.get("/tasks", response_model=list[schemas.TaskSummary])
def list_tasks(
    project_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    priority: Optional[str] = Query(None),
    assignee: Optional[str] = Query(None),
    q: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(models.Task)
    if project_id:
        query = query.filter(models.Task.project_id == project_id)
    if status:
        query = query.filter(models.Task.status == status)
    if priority:
        query = query.filter(models.Task.priority == priority)
    if assignee:
        query = query.filter(models.Task.assignee == assignee)
    if q:
        query = query.filter(models.Task.title.ilike(f"%{q}%"))
    tasks = query.order_by(models.Task.created_at.desc()).all()
    result = []
    for t in tasks:
        subtask_count = len(t.subtasks)
        result.append(schemas.TaskSummary(
            id=t.id, project_id=t.project_id, title=t.title,
            status=t.status, priority=t.priority, assignee=t.assignee,
            due_date=t.due_date, created_at=t.created_at, updated_at=t.updated_at,
            subtask_count=subtask_count,
        ))
    return result


@app.post("/tasks", response_model=schemas.TaskOut, status_code=201)
def create_task(body: schemas.TaskCreate, db: Session = Depends(get_db)):
    if not db.get(models.Project, body.project_id):
        raise HTTPException(404, "Project not found")
    task = models.Task(**body.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@app.get("/tasks/{task_id}", response_model=schemas.TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    return task


@app.put("/tasks/{task_id}", response_model=schemas.TaskOut)
def update_task(task_id: int, body: schemas.TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    for k, v in body.model_dump(exclude_unset=True).items():
        setattr(task, k, v)
    task.updated_at = datetime.now(timezone.utc).replace(tzinfo=None)
    db.commit()
    db.refresh(task)
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    db.delete(task)
    db.commit()


# ── Subtasks ──────────────────────────────────────────────────────────

@app.post("/tasks/{task_id}/subtasks", response_model=schemas.SubtaskOut, status_code=201)
def create_subtask(task_id: int, body: schemas.SubtaskCreate, db: Session = Depends(get_db)):
    if not db.get(models.Task, task_id):
        raise HTTPException(404, "Task not found")
    subtask = models.Subtask(task_id=task_id, **body.model_dump())
    db.add(subtask)
    db.commit()
    db.refresh(subtask)
    return subtask


@app.put("/subtasks/{subtask_id}", response_model=schemas.SubtaskOut)
def update_subtask(subtask_id: int, body: schemas.SubtaskUpdate, db: Session = Depends(get_db)):
    subtask = db.get(models.Subtask, subtask_id)
    if not subtask:
        raise HTTPException(404, "Subtask not found")
    for k, v in body.model_dump(exclude_unset=True).items():
        setattr(subtask, k, v)
    db.commit()
    db.refresh(subtask)
    return subtask


@app.delete("/subtasks/{subtask_id}", status_code=204)
def delete_subtask(subtask_id: int, db: Session = Depends(get_db)):
    subtask = db.get(models.Subtask, subtask_id)
    if not subtask:
        raise HTTPException(404, "Subtask not found")
    db.delete(subtask)
    db.commit()


# ── Comments ──────────────────────────────────────────────────────────

@app.post("/tasks/{task_id}/comments", response_model=schemas.CommentOut, status_code=201)
def create_comment(task_id: int, body: schemas.CommentCreate, db: Session = Depends(get_db)):
    if not db.get(models.Task, task_id):
        raise HTTPException(404, "Task not found")
    comment = models.Comment(task_id=task_id, **body.model_dump())
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@app.delete("/comments/{comment_id}", status_code=204)
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    comment = db.get(models.Comment, comment_id)
    if not comment:
        raise HTTPException(404, "Comment not found")
    db.delete(comment)
    db.commit()


# ── Dashboard ─────────────────────────────────────────────────────────

@app.get("/dashboard", response_model=schemas.DashboardOut)
def dashboard(project_id: Optional[int] = Query(None), db: Session = Depends(get_db)):
    query = db.query(models.Task)
    if project_id:
        query = query.filter(models.Task.project_id == project_id)
    tasks = query.all()

    total = len(tasks)
    by_status: Dict[str, int] = {"Todo": 0, "In Progress": 0, "Blocked": 0, "Done": 0}
    by_assignee: Dict[str, int] = {}
    overdue = 0
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    for t in tasks:
        by_status[t.status] = by_status.get(t.status, 0) + 1
        if t.assignee:
            by_assignee[t.assignee] = by_assignee.get(t.assignee, 0) + 1
        if t.due_date and t.due_date < now and t.status != "Done":
            overdue += 1

    done = by_status.get("Done", 0)
    completion_rate = round(done / total * 100, 1) if total else 0.0

    return schemas.DashboardOut(
        total=total,
        by_status=by_status,
        by_assignee=by_assignee,
        overdue=overdue,
        completion_rate=completion_rate,
    )
