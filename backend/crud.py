from sqlalchemy.orm import Session

import models
import schemas
from algorithms import insertion_sort, binary_search, linear_search


# --------------------------
# USER CRUD
# --------------------------

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        email=user.email
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_users(db: Session):
    return db.query(models.User).all()


# --------------------------
# PROJECT CRUD
# --------------------------

def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.Project(
        name=project.name,
        owner_id=project.owner_id
    )

    db.add(db_project)
    db.commit()
    db.refresh(db_project)

    return db_project


def get_projects(db: Session):
    return db.query(models.Project).all()


# --------------------------
# TASK CRUD
# --------------------------

def create_task(db: Session, task: schemas.TaskCreate):

    db_task = models.Task(
        title=task.title,
        status=task.status,
        priority=task.priority,
        due_date=task.due_date,
        project_id=task.project_id
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task


def get_tasks(db: Session):
    return db.query(models.Task).all()


def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()


def update_task(db: Session, task_id: int, task: schemas.TaskUpdate):

    db_task = get_task(db, task_id)

    if db_task:

        db_task.title = task.title
        db_task.status = task.status
        db_task.priority = task.priority
        db_task.due_date = task.due_date
        db_task.project_id = task.project_id

        db.commit()
        db.refresh(db_task)

    return db_task


def delete_task(db: Session, task_id: int):

    db_task = get_task(db, task_id)

    if db_task:
        db.delete(db_task)
        db.commit()

    return db_task

def search_tasks(db, status=None, priority=None):
    query = db.query(models.Task)

    if status:
        query = query.filter(models.Task.status == status)

    if priority:
        query = query.filter(models.Task.priority == priority)

    return query.all()




def paginate_tasks(db, skip=0, limit=5):
    return db.query(models.Task).offset(skip).limit(limit).all()


def task_stats(db):
    return {
        "total_tasks": db.query(models.Task).count(),
        "completed_tasks": db.query(models.Task).filter(models.Task.status == "Completed").count(),
        "pending_tasks": db.query(models.Task).filter(models.Task.status == "Pending").count()
    }



def quick_add_task(db: Session, title, priority, due_date, project_id):

    db_task = models.Task(
        title=title,
        status="Pending",
        priority=priority,
        due_date=due_date,
        project_id=project_id
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task


def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()


def sort_tasks(db: Session,order="as"):
    tasks = db.query(models.Task).all()

    records = []

    rank = {
        "low": 1,
        "medium": 2,
        "high": 3
    }

    for task in tasks:
        records.append({
            "id": task.id,
            "title": task.title,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date,
            "project_id": task.project_id,
            "rank": rank[task.priority]
        })

    insertion_sort(records, "rank")
    if order == "desc":
        records.reverse()

    for record in records:
        record.pop("rank")

    return records



def search_task_by_title(db: Session, title: str, algo="binary"):
    tasks = db.query(models.Task).all()

    records = []

    for task in tasks:
        records.append({
            "id": task.id,
            "title": task.title
        })

    if algo == "binary":
        insertion_sort(records, "title")
        index = binary_search(records, title, "title")
    else:
        index = linear_search(records, title, "title")

    if index == -1:
        return None

    return get_task(db, records[index]["id"])
