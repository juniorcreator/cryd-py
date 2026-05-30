from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI(title="Tasks CRUD API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

tasks: dict[str, dict] = {}

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    done: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    done: Optional[bool] = None


@app.get("/tasks", summary="Отримати всі задачі")
def get_tasks():
    return list(tasks.values())


@app.get("/tasks/{task_id}", summary="Отримати задачу за ID")
def get_task(task_id: str):
    task = tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Задачу не знайдено")
    return task


@app.post("/tasks", status_code=201, summary="Створити нову задачу")
def create_task(body: TaskCreate):
    task_id = str(uuid.uuid4())
    task = {"id": task_id, **body.model_dump()}
    tasks[task_id] = task
    return task


@app.put("/tasks/{task_id}", summary="Оновити задачу повністю")
def update_task(task_id: str, body: TaskCreate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Задачу не знайдено")
    tasks[task_id] = {"id": task_id, **body.model_dump()}
    return tasks[task_id]


@app.patch("/tasks/{task_id}", summary="Часткове оновлення задачі")
def patch_task(task_id: str, body: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Задачу не знайдено")
    update_data = body.model_dump(exclude_none=True)
    tasks[task_id].update(update_data)
    return tasks[task_id]


@app.delete("/tasks/{task_id}", status_code=204, summary="Видалити задачу")
def delete_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Задачу не знайдено")
    del tasks[task_id]
