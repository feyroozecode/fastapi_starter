from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.user import UserCreate, User, Token, PasswordReset, PasswordResetConfirm
from app.crud.user import user
from app.core.security import create_access_token, create_refresh_token
from app.core.email import send_email, generate_password_reset_email
from datetime import timedelta
from app.core.config import settings

router = APIRouter()


@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreate, db: Session = Depends(get_db)):
    existing_user = user.get_by_email(db, email=user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    existing_username = user.get_by_username(db, username=user_in.username)
    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )
    
    db_user = user.create(db, obj_in=user_in)
    return db_user


@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = user.authenticate(db, email=form_data.username, password=form_data.password)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active(db_user):
        raise HTTPException(status_code=400, detail="Inactive user")
    
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": db_user.email}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": db_user.email})
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/password-reset")
async def request_password_reset(password_reset: PasswordReset, db: Session = Depends(get_db)):
    db_user = user.get_by_email(db, email=password_reset.email)
    if not db_user:
        return {"message": "If the email exists, a password reset link has been sent"}
    
    reset_token = user.create_password_reset(db, user_id=db_user.id)
    reset_link = f"http://localhost:8000/reset-password?token={reset_token}"
    
    email_body = generate_password_reset_email(reset_link)
    await send_email(
        to_email=db_user.email,
        subject="Password Reset Request",
        body=email_body,
        is_html=True
    )
    
    return {"message": "If the email exists, a password reset link has been sent"}


@router.post("/password-reset/confirm")
async def confirm_password_reset(reset_data: PasswordResetConfirm, db: Session = Depends(get_db)):
    reset = user.verify_password_reset(db, token=reset_data.token)
    if not reset:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired reset token"
        )
    
    user.use_password_reset(db, reset=reset, new_password=reset_data.new_password)
    return {"message": "Password has been reset successfully"}