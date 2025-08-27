from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.todo import Todo, TodoCreate, TodoUpdate
from app.models.user import User
from app.crud.todo import todo
from app.core.deps import get_current_active_user

router = APIRouter()


@router.get("/", response_model=List[Todo])
async def read_todos(
    skip: int = 0,
    limit: int = 100,
    completed: bool = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if completed is not None:
        if completed:
            return todo.get_completed_by_owner(db, owner_id=current_user.id)
        else:
            return todo.get_pending_by_owner(db, owner_id=current_user.id)
    return todo.get_by_owner(db, owner_id=current_user.id, skip=skip, limit=limit)


@router.post("/", response_model=Todo, status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo_in: TodoCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return todo.create(db, obj_in=todo_in, owner_id=current_user.id)


@router.get("/{todo_id}", response_model=Todo)
async def read_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_todo = todo.get(db, id=todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if db_todo.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    return db_todo


@router.put("/{todo_id}", response_model=Todo)
async def update_todo(
    todo_id: int,
    todo_in: TodoUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_todo = todo.get(db, id=todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if db_todo.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    return todo.update(db, db_obj=db_todo, obj_in=todo_in)


@router.delete("/{todo_id}")
async def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_todo = todo.get(db, id=todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if db_todo.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    todo.delete(db, id=todo_id)
    return {"message": "Todo deleted successfully"}