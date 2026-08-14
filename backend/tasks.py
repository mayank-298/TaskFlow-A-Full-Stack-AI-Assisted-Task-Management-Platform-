from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from dependencies import get_db
from typing import Optional
from ai_parser import mock_parse

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post("/", response_model=schemas.TaskResponse, status_code=201)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)

@router.get("/search", response_model=list[schemas.TaskResponse])
def search_tasks(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    db: Session = Depends(get_db)
):
    return crud.search_tasks(db, status, priority)

@router.get("/sort", response_model=list[schemas.TaskResponse])
def sort_tasks(order: str = "asc", db: Session = Depends(get_db)):
    return crud.sort_tasks(db, order)

@router.get("/paginate", response_model=list[schemas.TaskResponse])
def paginate_tasks(
    skip: int = 0,
    limit: int = 5,
    db: Session = Depends(get_db)
):
    return crud.paginate_tasks(db, skip, limit)

@router.get("/stats")
def task_stats(db: Session = Depends(get_db)):
    return crud.task_stats(db)


@router.post("/quick-add", response_model=schemas.TaskResponse, status_code=201)
def quick_add(
    data: schemas.QuickAddRequest,
    db: Session = Depends(get_db)
):
    parsed = mock_parse(data.description)
    project = crud.get_project(db, data.project_id)

    if not project:
        raise HTTPException(
            status_code=422,
            detail="Project does not exist"
        )

    return crud.quick_add_task(
        db,
        parsed["title"],
        parsed["priority"],
        parsed["due_date"],
        data.project_id
    )


@router.get("/search/title", response_model=schemas.TaskResponse)
def search_task(
    title: str,
    algo: str = "binary",
    db: Session = Depends(get_db)
):
    task = crud.search_task_by_title(db, title, algo)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.get("/", response_model=list[schemas.TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db)


@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, task: schemas.TaskUpdate, db: Session = Depends(get_db)):
    updated = crud.update_task(db, task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}



