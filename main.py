from fastapi import FastAPI, HTTPException
from typing import Dict
from models import Task,TaskInDB

app = FastAPI()


tasks: Dict[int, TaskInDB] = {}
task_id_counter = 1


@app.get("/tasks")
def get_tasks():
    return list(tasks.values())


@app.post("/tasks", status_code=201)
def create_task(task: Task):
    global task_id_counter
    new_task = TaskInDB(id=task_id_counter, **task.dict())
    tasks[task_id_counter] = new_task
    task_id_counter += 1
    return new_task


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    updated = TaskInDB(id=task_id, **task.dict())
    tasks[task_id] = updated
    return updated


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    del tasks[task_id]
    return None

