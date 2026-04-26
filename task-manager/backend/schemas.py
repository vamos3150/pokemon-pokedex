from __future__ import annotations
from datetime import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel


# ── Subtask ──────────────────────────────
class SubtaskBase(BaseModel):
    title: str
    status: str = "Todo"


class SubtaskCreate(SubtaskBase):
    pass


class SubtaskUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[str] = None


class SubtaskOut(SubtaskBase):
    id: int
    task_id: int
    model_config = {"from_attributes": True}


# ── Comment ──────────────────────────────
class CommentCreate(BaseModel):
    content: str


class CommentOut(BaseModel):
    id: int
    task_id: int
    content: str
    created_at: datetime
    model_config = {"from_attributes": True}


# ── Task ──────────────────────────────────
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "Todo"
    priority: str = "Medium"
    assignee: Optional[str] = None
    due_date: Optional[datetime] = None


class TaskCreate(TaskBase):
    project_id: int


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    assignee: Optional[str] = None
    due_date: Optional[datetime] = None
    project_id: Optional[int] = None


class TaskOut(TaskBase):
    id: int
    project_id: int
    created_at: datetime
    updated_at: datetime
    subtasks: List[SubtaskOut] = []
    comments: List[CommentOut] = []
    model_config = {"from_attributes": True}


class TaskSummary(BaseModel):
    id: int
    project_id: int
    title: str
    status: str
    priority: str
    assignee: Optional[str]
    due_date: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    subtask_count: int = 0
    model_config = {"from_attributes": True}


# ── Project ───────────────────────────────
class ProjectCreate(BaseModel):
    name: str


class ProjectUpdate(BaseModel):
    name: Optional[str] = None


class ProjectOut(BaseModel):
    id: int
    name: str
    created_at: datetime
    task_count: int = 0
    model_config = {"from_attributes": True}


# ── Dashboard ─────────────────────────────
class DashboardOut(BaseModel):
    total: int
    by_status: Dict[str, int]
    by_assignee: Dict[str, int]
    overdue: int
    completion_rate: float
