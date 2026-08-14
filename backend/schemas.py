from typing import Optional
from pydantic import BaseModel, Field, field_validator


# -----------------------------
# User Schemas
# -----------------------------
class UserCreate(BaseModel):
    name: str
    email: str


class UserResponse(UserCreate):
    id: int

    model_config = {
        "from_attributes": True
    }


# -----------------------------
# Project Schemas
# -----------------------------
class ProjectCreate(BaseModel):
    name: str
    owner_id: int


class ProjectResponse(ProjectCreate):
    id: int

    model_config = {
        "from_attributes": True
    }


# -----------------------------
# Task Schemas
# -----------------------------
class TaskCreate(BaseModel):
    title: str
    status: str = "Pending"

    priority: str = Field(
        ...,
        pattern="^(low|medium|high)$"
    )

    due_date: Optional[str] = None
    project_id: int

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if not value.strip():
            raise ValueError("Title cannot be empty")
        return value


class TaskUpdate(BaseModel):
    title: str
    status: str
    priority: str = Field(
        ...,
        pattern="^(low|medium|high)$"
    )

    due_date: Optional[str] = None
    project_id: int


class TaskResponse(TaskCreate):
    id: int

    model_config = {
        "from_attributes": True
    }

class QuickAddRequest(BaseModel):
    description: str
    project_id: int


class ParsedTask(BaseModel):
    title: str
    priority: str
    due_date: str | None = None