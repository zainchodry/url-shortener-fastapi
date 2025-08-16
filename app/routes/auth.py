from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.schemas import *
from app.models import *
from app import models 
from app.database import *
from app.utils.jwt_handler import *

router = APIRouter()


@router.post("/me", response_model=UserCreate)
def get_me(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return current_user



@router.post("/{user_id}", response_model=UserCreate)
def get_user(user_id:int, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail = "User Not Found")
    
    return db_user


