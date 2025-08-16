from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app.utils.jwt_handler import *
from app.database import *
from app import models


router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/{short_code}", response_model=URLWithClicks)
def get_url_analytics(
    short_code: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_url = db.query(models.ShortURL).filter(models.ShortURL.short_code == short_code).first()

    if not db_url:
        raise HTTPException(status_code=404, detail="URL Not Found")

    if db_url.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not Authorized To View Analytics")

    return URLWithClicks(
        short_code=db_url.short_code,
        original_url=db_url.original_url,
        total_clicks=len(db_url.clicks),
        clicks=db_url.clicks
    )
