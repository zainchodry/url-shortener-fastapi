from pydantic import BaseModel, EmailStr, HttpUrl
from typing import List, Optional
from datetime import datetime



class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str




class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr

    class Config:
        orm_mode = True




class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"




class ShortURLCreate(BaseModel):
    original_url: HttpUrl
    custom_alias: Optional[str] = None



class ShortURLOut(BaseModel):
    short_code: str
    original_url: str
    created_at: datetime
    owner_id: int
    class Config:
        from_attributes = True



class ClickOut(BaseModel):
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    country: Optional[str] = None
    timestamp: datetime
    class Config:
        from_attributes = True


class URLWithClicks(BaseModel):
    short_code: str
    original_url: str
    total_clicks: int
    clicks: List[ClickOut]

    