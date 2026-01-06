from pydantic import BaseModel

class AdminTaskCreate(BaseModel):
    title: str
    description: str
    intern_email: str

class InterTaskCreate(BaseModel):
    title: str
    description: str

class TaskUpdateStatus(BaseModel):
    title: str
    new_status: str