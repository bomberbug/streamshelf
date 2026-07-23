from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db
from ..security import get_current_user

router = APIRouter(prefix="/api/watchlist", tags=["watchlist"])


@router.get("", response_model=list[schemas.WatchlistItemOut])
def get_watchlist(
    user: models.User = Depends(get_current_user), db: Session = Depends(get_db)
):
    items = db.scalars(
        select(models.WatchlistItem)
        .where(models.WatchlistItem.user_id == user.id)
        .order_by(models.WatchlistItem.added_at.desc())
    ).all()
    return items


@router.post("/{title_id}", response_model=schemas.WatchlistItemOut, status_code=status.HTTP_201_CREATED)
def add_to_watchlist(
    title_id: int,
    user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    title = db.get(models.Title, title_id)
    if title is None:
        raise HTTPException(status_code=404, detail="Title not found")
    duplicate = db.scalar(
        select(models.WatchlistItem).where(
            models.WatchlistItem.user_id == user.id,
            models.WatchlistItem.title_id == title_id,
        )
    )
    if duplicate:
        raise HTTPException(status_code=409, detail="Title already in watchlist")
    item = models.WatchlistItem(user_id=user.id, title_id=title_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{title_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_from_watchlist(
    title_id: int,
    user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = db.scalar(
        select(models.WatchlistItem).where(
            models.WatchlistItem.user_id == user.id,
            models.WatchlistItem.title_id == title_id,
        )
    )
    if item is None:
        raise HTTPException(status_code=404, detail="Title not in watchlist")
    db.delete(item)
    db.commit()
