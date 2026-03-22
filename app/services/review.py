# crud/crud_review.py
from typing import List
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.review import Review
from app.services.product import get_product_by_id
from app.schemas.review import ReviewCreate
from app.models.user import User

async def create_review(
        review_data: ReviewCreate, 
        session: AsyncSession, 
        current_user: User, 
        product_id: int
    ) -> Review:
    new_product = await get_product_by_id(product_id, session)
    if not new_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {product_id} not found."
        )
    
    review_dict = review_data.model_dump()
    db_review = Review(**review_dict, user_id=current_user.id, product_id=product_id)
    
    session.add(db_review)
    await session.commit()
    await session.refresh(db_review)
    return db_review

async def get_reviews_for_product(product_id: int, session: AsyncSession) -> List[Review]:
    """
    Retrieves all reviews for a specific product.
    """
    statement = select(Review).where(Review.product_id == product_id)
    result = await session.execute(statement)
    return result.scalars().all()