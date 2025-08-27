from sqlalchemy.orm import Session
from typing import Optional, List
from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate


class CRUDTodo:
    def get(self, db: Session, id: int) -> Optional[Todo]:
        return db.query(Todo).filter(Todo.id == id).first()

    def get_by_owner(self, db: Session, owner_id: int, skip: int = 0, limit: int = 100) -> List[Todo]:
        return db.query(Todo).filter(Todo.owner_id == owner_id).offset(skip).limit(limit).all()

    def get_multi(self, db: Session, skip: int = 0, limit: int = 100) -> List[Todo]:
        return db.query(Todo).offset(skip).limit(limit).all()

    def create(self, db: Session, obj_in: TodoCreate, owner_id: int) -> Todo:
        db_obj = Todo(**obj_in.model_dump(), owner_id=owner_id)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: Todo, obj_in: TodoUpdate) -> Todo:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: int) -> Todo:
        obj = db.query(Todo).get(id)
        db.delete(obj)
        db.commit()
        return obj

    def get_completed_by_owner(self, db: Session, owner_id: int) -> List[Todo]:
        return db.query(Todo).filter(Todo.owner_id == owner_id, Todo.completed == True).all()

    def get_pending_by_owner(self, db: Session, owner_id: int) -> List[Todo]:
        return db.query(Todo).filter(Todo.owner_id == owner_id, Todo.completed == False).all()


todo = CRUDTodo()