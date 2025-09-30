from pydantic import BaseModel
from datetime import date
from typing import Optional
class TaskResponse(BaseModel):
    id:int
    status:str
    title:str
    due_date: Optional[date] = None
    