from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends

from ..services.order import *
from ..models.user import User
from ..core.deps import get_session, get_current_user


router = APIRouter()



@router.get("/items")    
async def cart_items_func(
            db: AsyncSession = Depends(get_session),
            user: User = Depends(get_current_user),
        ):
        return await cart_items(db, user)


@router.post("/cart")
async def add_to_cart_func(
        variants_id: int,
        quantity: int ,
        db: AsyncSession = Depends(get_session),   
        user: User = Depends(get_current_user)
    ):
        return await add_to_cart(db, variants_id, quantity, user)


@router.post("/checkout")
async def checkout_func(
            db: AsyncSession = Depends(get_session),
            user: User = Depends(get_current_user),
            ):
        
        return await checkout(db, user)