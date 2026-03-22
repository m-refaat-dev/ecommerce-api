from fastapi import APIRouter, Depends, Query, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from fastapi import HTTPException
from sqlalchemy.orm import selectinload
from typing import List

from app.core.deps import get_session
from app.models.product import Product
from app.models.product import Product, ProductVariant
from app.schemas.product import ProductCreate, ProductUpdate, VariantCreate, ProductPublic
from app.services.product import *
from app.core.deps import require_role

router = APIRouter()



@router.get("/")
async def get_products_func(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    category_id: int | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    search: str | None = None,
    session: AsyncSession = Depends(get_session)
):
    return await get_products(
        session=session,
        page=page,
        limit=limit,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        search=search
    )


# GET single product
@router.get("/{product_id}")
async def get_product_func(
    product_id: int,
    session: AsyncSession = Depends(get_session)
):
    return await get_product(product_id, session)


# CREATE product (Admin only)
@router.post("/", status_code=201)
async def create_product_func(
    data: ProductCreate,
    session: AsyncSession = Depends(get_session),
    user = Depends(require_role("Admin"))
):
    return await create_product(data, session)


# UPDATE product (Admin)
@router.put("/{product_id}")
async def update_product_func(
    product_id: int,
    data: ProductUpdate,
    session: AsyncSession = Depends(get_session),
    user = Depends(require_role("Admin"))
):
    return await update_product(product_id, data, session)


"""SOFT DELETE (never hard delete products in real life)
Instead of deleting, mark inactive:"""
@router.delete("/{product_id}")
async def delete_product_func(
    product_id: int,
    session: AsyncSession = Depends(get_session),
    user = Depends(require_role("Admin"))
):
    return await delete_product(product_id, session)


# ADD variant to existing product
@router.post("/{product_id}/variants", status_code=201)
async def add_variant_func(
    product_id: int,
    data: VariantCreate,
    session: AsyncSession = Depends(get_session),
    user = Depends(require_role("Admin"))
):
    return await add_variant(product_id, data, session)


# DELETE variant
@router.delete("/variants/{variant_id}")
async def delete_variant_func(
    variant_id: int,
    session: AsyncSession = Depends(get_session),
    user = Depends(require_role("Admin"))
):
    return await delete_variant(variant_id, session)


@router.post("/upload-image/{}")
async def upload_product_image_func(
        product_id: int, 
        file: UploadFile , 
        upload_dir: str,
        db: AsyncSession = Depends(get_session),
        admin= Depends(require_role("Admin"))
    ):
    return await upload_product_image(product_id, file, db, upload_dir) 
    