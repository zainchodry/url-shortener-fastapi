from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app import models, schemas
from app.new_utils import *
from datetime import datetime
from app.utils.jwt_handler import *
from app.database import *


router = APIRouter(prefix="/urls", tags=["URLs"])


@router.post("/shorten", response_model=schemas.ShortURLOut)
def shorten_url(
    url_data: schemas.ShortURLCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    short_code = url_data.custom_alias or generate_short_code()
    existing = db.query(models.ShortURL).filter(models.ShortURL.short_code == short_code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Alias already taken")

    db_url = models.ShortURL(
        original_url=str(url_data.original_url),
        short_code=short_code,
        owner_id=current_user.id
    )
    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    
    generate_qr_code_png(db_url.original_url, short_code)

    return db_url


@router.get("/{short_code}")
def redirect(short_code: str, request: Request, db: Session = Depends(get_db)):
    db_url = db.query(models.ShortURL).filter(models.ShortURL.short_code == short_code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")

    
    click = models.Click(
        ip_address=request.client.host,
        user_agent=request.headers.get("user-agent"),
        timestamp=datetime.utcnow(),
        url_id=db_url.id
    )
    db.add(click)
    db_url.clicks.append(click)
    db.commit()

    return RedirectResponse(db_url.original_url)


@router.delete("/{short_code}")
def delete_url(
    short_code: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_url = db.query(models.ShortURL).filter(models.ShortURL.short_code == short_code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    if db_url.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this URL")

    db.delete(db_url)
    db.commit()
    return {"detail": "URL deleted successfully"}
