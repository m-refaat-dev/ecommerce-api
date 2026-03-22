from pydantic import BaseModel, ConfigDict
from typing import Optional


class CategoryBase(BaseModel):
    name: str



class CategoryCreate(CategoryBase):
    parent_id: Optional[int] = None 


class CategoryPublic(CategoryBase):
    id: int
    parent_id: int

    model_config = ConfigDict(from_attributes=True)