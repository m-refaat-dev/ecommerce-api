from pydantic import BaseModel
from typing import List, Optional


class VariantCreate(BaseModel):
    size: str
    color: str
    price: float
    quantity_in_stock: int


class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    category_id: int
   


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    category_id: Optional[int] = None
    is_active: Optional[bool] = None


class ProductPublic(BaseModel):
    name: str
    description: str
    is_active: bool

    category_id: int
    variants: List[VariantCreate]