from pydantic import BaseModel , Field
from datetime import datetime 
from typing import Optional 
    
class TodoListCreate(BaseModel):
  content : str 
  date : Optional[datetime] = None 

class TodoListUpdate(BaseModel):
  content : Optional[str] = None 
  date: Optional[datetime] = None

class TodoListResponse(BaseModel):
  id : int 
  content: str
  date: Optional[datetime] = None
  class Config : 
    from_attributes = True