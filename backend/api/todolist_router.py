from fastapi import APIRouter , status , Depends , HTTPException
from database.db__init__ import get_db
from sqlalchemy.orm import Session 
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from models.todolist import TodoList  as TodoListModel
from schemas.todo import TodoListCreate , TodoListUpdate , TodoListResponse
todolist_router = APIRouter(prefix = "/todos" , tags=["TodoList"])

@todolist_router.get('/')
def get_todolist(db : Session = Depends(get_db)):
  todolist = db.query(TodoListModel).all()
  return JSONResponse(  
    status_code= status.HTTP_200_OK ,
    content = {
      "success" : True , 
      "message" : "Lấy danh sách todolist thành công",
      "payload" : {
        "todolist" : jsonable_encoder(todolist)
      }
    }
  )

@todolist_router.post('/')
def create_todo(
  data : TodoListCreate,
  db : Session = Depends(get_db),
  ):
  if not data.date : 
    new_work = TodoListModel(content=data.content)
  new_work = TodoListModel(content = data.content , date = data.date)
  db.add(new_work)
  db.commit()  
  db.refresh(new_work)
  new_work = TodoListResponse.model_validate(new_work)
  return JSONResponse(
    status_code=status.HTTP_201_CREATED,
    content = {
      "success" : True,
      "message" : "Thêm công việc thành công",
      "payload" : {
        "new_work" : jsonable_encoder(new_work)
      }
    }
  )

@todolist_router.delete('/{id}')
def remove_todo(
  id : int ,
  db : Session = Depends(get_db)
):
  work = db.query(TodoListModel).filter(TodoListModel.id == id).first()
  if not work :
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND , 
      detail = "Không có công việc tương ứng"
    )
  db.delete(work)
  db.commit()
  return JSONResponse(
    status_code=status.HTTP_200_OK , 
    content = {
      "success" : True , 
      "message" : "Xóa công việc thành công",
      "payload" : {
        "work" : jsonable_encoder(work)
      }
    }
  )

@todolist_router.put('/{id}')
def modify_todo(
  id : int ,
  data : TodoListUpdate ,
  db : Session = Depends(get_db)
):
  todo = db.query(TodoListModel).filter(TodoListModel.id == id).first()
  if not todo :
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND , 
      detail = "Không có công việc tương ứng"
    )
  update_data = data.model_dump(exclude_unset=True)
  
  for key , value in update_data.items():
    setattr(todo , key , value)
  
  db.commit()
  db.refresh(todo)
  
  return JSONResponse(
    status_code=status.HTTP_200_OK , 
    content = {
      "success" : True,
      "message" : "Cập nhập dữ liệu thành công" , 
      "payload" : {
        "todo" : jsonable_encoder(todo)
      }
    }
  )

  
@todolist_router.get('/{id}')
def get_a_todo(
  id : int , 
  db : Session = Depends(get_db),
):
  work = db.query(TodoListModel).filter(TodoListModel.id == id).first()
  if not work : 
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND , 
      detail = "Không có công việc tương ứng"
    )
  return JSONResponse(
    status_code=status.HTTP_200_OK ,
    content = {
      "success" : True,
      "message" : "Xem công việc thành công",
      "payload" : {
        "work" : jsonable_encoder(work)
      }
    }
  )