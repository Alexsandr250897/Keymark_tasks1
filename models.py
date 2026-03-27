from pydantic import BaseModel
from typing import Optional


class Task(BaseModel):
    title: str
    discription: Optional[str] = None
    done: bool = False


class TaskInDB(Task):
    id: int