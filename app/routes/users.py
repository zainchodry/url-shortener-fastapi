from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app.database import *
from fastapi import APIRouter, HTTPException, Depends, status
from app.utils.jwt_handler import *



router = APIRouter()
@router.post("/login", response_model = Token)
def login(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or db_user.password != user.password:
        raise HTTPException(status_code=404, detail = "Invalid Credentials")
    
    token = access_token({"sub":db_user.email})
    return {"access_token":token, "token_type":"bearer"}



@router.post("/register", response_model=UserOut)
def register(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=404, detail = "Email Already Exists")
    
    if len(user.password) < 8:
        raise HTTPException(status_code=404, detail = "Password Must Be Greater Than 8")
    
    new_user = User(**user.dict())

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user



