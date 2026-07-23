from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, Index, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    watchlist_items: Mapped[list["WatchlistItem"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class Title(Base):
    __tablename__ = "titles"
    __table_args__ = (
        # Composite index supporting the most common filter combination.
        Index("ix_titles_type_genre_year", "type", "genre", "release_year"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    type: Mapped[str] = mapped_column(String(10))  # "movie" | "show"
    genre: Mapped[str] = mapped_column(String(50), index=True)
    release_year: Mapped[int] = mapped_column(index=True)
    rating: Mapped[float] = mapped_column(default=0.0)  # 0–10 catalog rating
    description: Mapped[str] = mapped_column(String(1000), default="")

    watchlist_items: Mapped[list["WatchlistItem"]] = relationship(back_populates="title")


class WatchlistItem(Base):
    __tablename__ = "watchlist_items"
    __table_args__ = (
        UniqueConstraint("user_id", "title_id", name="uq_watchlist_user_title"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    title_id: Mapped[int] = mapped_column(ForeignKey("titles.id"))
    added_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    user: Mapped[User] = relationship(back_populates="watchlist_items")
    title: Mapped[Title] = relationship(back_populates="watchlist_items")
