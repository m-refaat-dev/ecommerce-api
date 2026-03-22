from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category
from app.schemas.category import CategoryCreate

async def create_category(category_data: CategoryCreate, session: AsyncSession) -> Category:
    """
    Creates a new category.
    """
    category = Category(**category_data.model_dump())
    session.add(category)
    await session.commit()
    await session.refresh(category)
    return category

async def get_all_categories(session: AsyncSession) -> List[Category]:
    """
    Retrieves all categories.
    """
    statement = select(Category)
    result = await session.execute(statement)
    return result.scalars().all()

async def get_category_by_id(category_id: int, session: AsyncSession) -> Category | None:
    """
    Retrieves a category by its ID.
    """
    statement = select(Category).where(Category.id == category_id)
    result = await session.execute(statement)
    return result.scalar_one_or_none()