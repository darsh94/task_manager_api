from pydantic import BaseModel
class TasksRequest(BaseModel):
    title:str
    status:str