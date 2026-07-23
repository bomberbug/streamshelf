from pydantic import BaseModel, ConfigDict, EmailStr, Field


class TitleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    type: str
    genre: str
    release_year: int
    rating: float
    description: str


class PaginatedTitles(BaseModel):
    items: list[TitleOut]
    total: int
    page: int
    page_size: int
    cached: bool = False


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class WatchlistItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: TitleOut
