from __future__ import annotations
from pydantic import BaseModel, EmailStr, Field
from typing import List, TYPE_CHECKING


if TYPE_CHECKING:
    from .review import ReviewPublic

class UserBase(BaseModel):
    email: EmailStr
    

class UserCreate(UserBase):
    password: str
    role: str = "Admin"


class UserPublic(UserBase):
    id: int


class UserPublicWithReviews(UserPublic):
    reviews: List["ReviewPublic"] = Field(default_factory=list)