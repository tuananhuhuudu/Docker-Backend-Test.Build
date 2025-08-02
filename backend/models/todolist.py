from models.base import Base 
from sqlalchemy import Column , String , Integer , DateTime 
from datetime import datetime
class TodoList(Base):
  
  id = Column(Integer, primary_key=True, autoincrement=True)
  content = Column(String(255))
  date = Column(DateTime , nullable=True)
  