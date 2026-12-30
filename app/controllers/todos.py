from fastapi import APIRouter, Depends
from app.deps import current_user, get_todo_service
from app.schemas import TodoIn, TodoOut, ItemIn, ItemOut
router = APIRouter(prefix="/todos", tags=["todos"])
@router.get("", response_model=list[TodoOut])
def list_todos(user=Depends(current_user), service=Depends(get_todo_service)):
    return service.list_todos(user.id)
@router.post("", status_code=201, response_model=TodoOut)
def create_todo(body: TodoIn, user=Depends(current_user), service=Depends(get_todo_service)):
    return service.create(user.id, body.title)
@router.get("/{todo_id}", response_model=TodoOut)
def get_todo(todo_id: int, user=Depends(current_user), service=Depends(get_todo_service)):
    return service.get(user.id, todo_id)
@router.put("/{todo_id}", response_model=TodoOut)
def update_todo(todo_id: int, body: TodoIn, user=Depends(current_user), service=Depends(get_todo_service)):
    return service.update(user.id, todo_id, body.title)
@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: int, user=Depends(current_user), service=Depends(get_todo_service)):
    service.delete(user.id, todo_id)
@router.post("/{todo_id}/items", status_code=201, response_model=ItemOut)
def create_item(todo_id: int, body: ItemIn, user=Depends(current_user), service=Depends(get_todo_service)):
    return service.add_item(user.id, todo_id, body.name, body.done)
@router.get("/{todo_id}/items/{item_id}", response_model=ItemOut)
def get_item(todo_id: int, item_id: int, user=Depends(current_user), service=Depends(get_todo_service)):
    return service.get_item(user.id, todo_id, item_id)
@router.put("/{todo_id}/items/{item_id}", response_model=ItemOut)
def update_item(todo_id: int, item_id: int, body: ItemIn, user=Depends(current_user), service=Depends(get_todo_service)):
    return service.update_item(user.id, todo_id, item_id, body.name, body.done)
@router.delete("/{todo_id}/items/{item_id}", status_code=204)
def delete_item(todo_id: int, item_id: int, user=Depends(current_user), service=Depends(get_todo_service)):
    service.delete_item(user.id, todo_id, item_id)
