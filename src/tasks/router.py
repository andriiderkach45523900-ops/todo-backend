from fastapi import APIRouter, HTTPException

from tasks.models import Task
from tasks.service import TaskService

task_service = TaskService()
router = APIRouter()


@router.get("/tasks")
def get_all():
    return task_service.get_all()


@router.post("/tasks", status_code=201)
def create_task(task: Task):
    return task_service.create(task)


@router.put("/tasks/{item_id}")
def update(item_id: int, updated: Task):
    result = task_service.update(item_id, updated)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Item not found")


@router.delete("/tasks/{item_id}", status_code=204)
def delete_task(item_id: int):
    if not task_service.delete(item_id):
        raise HTTPException(status_code=404, detail="Item not found")
