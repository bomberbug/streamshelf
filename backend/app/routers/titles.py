from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from .. import cache, models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/titles", tags=["titles"])

_SORTS = {
    "year_desc": models.Title.release_year.desc(),
    "year_asc": models.Title.release_year.asc(),
    "rating_desc": models.Title.rating.desc(),
    "name_asc": models.Title.name.asc(),
}


@router.get("", response_model=schemas.PaginatedTitles)
def list_titles(
    search: str | None = Query(None, max_length=100),
    genre: str | None = Query(None, max_length=50),
    type: str | None = Query(None, pattern="^(movie|show)$"),
    year_from: int | None = Query(None, ge=1900, le=2100),
    year_to: int | None = Query(None, ge=1900, le=2100),
    sort: str = Query("rating_desc", pattern="^(year_desc|year_asc|rating_desc|name_asc)$"),
    page: int = Query(1, ge=1),
    page_size: int = Query(12, ge=1, le=50),
    db: Session = Depends(get_db),
):
    # Cache key = normalized query params. Catalog data is read-mostly, so a
    # short TTL keeps hot queries cheap without an invalidation protocol.
    cache_key = (
        f"titles:{search or ''}:{genre or ''}:{type or ''}"
        f":{year_from or ''}:{year_to or ''}:{sort}:{page}:{page_size}"
    )
    if (hit := cache.get_json(cache_key)) is not None:
        return schemas.PaginatedTitles(**hit, cached=True)

    stmt = select(models.Title)
    if search:
        pattern = f"%{search.lower()}%"
        stmt = stmt.where(
            or_(
                func.lower(models.Title.name).like(pattern),
                func.lower(models.Title.description).like(pattern),
            )
        )
    if genre:
        stmt = stmt.where(func.lower(models.Title.genre) == genre.lower())
    if type:
        stmt = stmt.where(models.Title.type == type)
    if year_from:
        stmt = stmt.where(models.Title.release_year >= year_from)
    if year_to:
        stmt = stmt.where(models.Title.release_year <= year_to)

    total = db.scalar(select(func.count()).select_from(stmt.subquery()))
    rows = db.scalars(
        stmt.order_by(_SORTS[sort]).offset((page - 1) * page_size).limit(page_size)
    ).all()

    payload = schemas.PaginatedTitles(
        items=[schemas.TitleOut.model_validate(r) for r in rows],
        total=total or 0,
        page=page,
        page_size=page_size,
    )
    cache.set_json(cache_key, payload.model_dump(exclude={"cached"}))
    return payload


@router.get("/genres", response_model=list[str])
def list_genres(db: Session = Depends(get_db)):
    rows = db.scalars(
        select(models.Title.genre).distinct().order_by(models.Title.genre)
    ).all()
    return list(rows)


@router.get("/{title_id}", response_model=schemas.TitleOut)
def get_title(title_id: int, db: Session = Depends(get_db)):
    title = db.get(models.Title, title_id)
    if title is None:
        raise HTTPException(status_code=404, detail="Title not found")
    return title
