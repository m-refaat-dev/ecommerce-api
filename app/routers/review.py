from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.core.deps import get_session
from app.services import review, product
from app.schemas.review import ReviewCreate, ReviewPublic
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter()

# Note: In a real application, user_id would be extracted from a JWT token
# after the user logs in. For this example, we'll pass it in the body
# or as a query parameter for simplicity.


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ReviewPublic)
async def create_new_review(
    product_id: int,
    review_data: ReviewCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    new_review = await review.create_review(review_data, session, current_user, product_id)
    return new_review


@router.get("/product/{product_id}", response_model=List[ReviewPublic])
async def get_reviews_by_product(
    product_id: int,
    session: AsyncSession = Depends(get_session)
):
    """
    Get all reviews for a specific product.
    """
    reviews = await review.get_reviews_for_product(product_id, session)
    return reviews