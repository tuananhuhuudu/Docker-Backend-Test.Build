from fastapi import FastAPI 
from api.todolist_router import todolist_router
from models.base import Base
from database.db__init__ import create_db_and_tables
def create_app()->FastAPI:
  app = FastAPI()
  
  create_db_and_tables()
  app.include_router(router=todolist_router)
  
  return app 
