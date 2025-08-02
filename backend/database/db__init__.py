from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
from models.base import Base 
from core.config import settings 
from typing import Generator
engine = create_engine(settings.DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False , autocommit = False , bind = engine)
# Base.metadata.create_all(bind = engine)

def create_db_and_tables():
  Base.metadata.create_all(bind = engine)
def get_db() ->Generator :
  try : 
    db = SessionLocal()
    yield db 
  finally : 
    db.close()
    
    

