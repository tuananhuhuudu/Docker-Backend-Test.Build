from sqlalchemy.ext.declarative import as_declarative , declared_attr
from typing import * 

@as_declarative()
class Base : 
  __abstract__ = True 
  __name__ : str 
  
  @declared_attr 
  def __tablename__(cls):
    return cls.__name__.lower()

