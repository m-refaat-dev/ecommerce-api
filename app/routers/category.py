from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_session
from app.services.category import create_category, get_all_categories, get_category_by_id
from app.schemas.category import CategoryCreate, CategoryPublic

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=CategoryPublic)
async def create_new_category(
    category_data: CategoryCreate,
    session: AsyncSession = Depends(get_session)
):
    """
    Create a new product category.
    """
    new_category = await create_category(category_data, session)
    return new_category

@router.get("/", response_model=List[CategoryPublic])
async def get_all_categories_list(
    session: AsyncSession = Depends(get_session)
):
    """
    Get a list of all categories.
    """
    categories = await get_all_categories(session)
    return categories

@router.get("/{category_id}", response_model=CategoryPublic)
async def get_category_details(
    category_id: int,
    session: AsyncSession = Depends(get_session)
):
    """
    Get details for a specific category by ID.
    """
    category = await get_category_by_id(category_id, session)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with ID {category_id} not found."
        )
    return category