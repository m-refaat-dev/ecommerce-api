from pydantic import BaseModel


class ReviewBase(BaseModel):
    text: str
    rating: int


class ReviewCreate(ReviewBase):
    pass


class ReviewPublic(ReviewBase):
    id: int
    product_id: int
    user_id: int 