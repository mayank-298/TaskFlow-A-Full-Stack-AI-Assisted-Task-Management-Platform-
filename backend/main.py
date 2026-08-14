from fastapi import FastAPI

from database import engine
from models import Base

from users import router as user_router
from projects import router as project_router
from tasks import router as task_router
from middleware import log_requests
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()




app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "https://taskflow-frontend-rjgt.onrender.com"
],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

app.middleware("http")(log_requests)

app.include_router(user_router)
app.include_router(project_router)
app.include_router(task_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to TaskFlow API"
    }