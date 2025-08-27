from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.user import User, UserUpdate
from app.models.user import User as UserModel
from app.crud.user import user
from app.core.deps import get_current_active_user, get_current_admin_user

router = APIRouter()


@router.get("/me", response_model=User)
async def read_user_me(current_user: UserModel = Depends(get_current_active_user)):
    return current_user


@router.put("/me", response_model=User)
async def update_user_me(
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_active_user)
):
    if user_in.email and user.get_by_email(db, email=user_in.email) and user_in.email != current_user.email:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    if user_in.username and user.get_by_username(db, username=user_in.username) and user_in.username != current_user.username:
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )
    
    return user.update(db, db_obj=current_user, obj_in=user_in)


@router.get("/", response_model=List[User])
async def read_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_admin_user)
):
    return user.get_multi(db, skip=skip, limit=limit)


@router.get("/{user_id}", response_model=User)
async def read_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_admin_user)
):
    db_user = user.get(db, id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.put("/{user_id}", response_model=User)
async def update_user(
    user_id: int,
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_admin_user)
):
    db_user = user.get(db, id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user_in.email and user.get_by_email(db, email=user_in.email) and user_in.email != db_user.email:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    if user_in.username and user.get_by_username(db, username=user_in.username) and user_in.username != db_user.username:
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )
    
    return user.update(db, db_obj=db_user, obj_in=user_in)


@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_admin_user)
):
    db_user = user.get(db, id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if db_user.id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot delete yourself")
    
    user.delete(db, id=user_id)
    return {"message": "User deleted successfully"}