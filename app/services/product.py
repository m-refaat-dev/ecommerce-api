from fastapi import Query, HTTPException, UploadFile
from typing import List
from sqlalchemy import select, or_, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
import os
from uuid import uuid4
import shutil

from app import httpexceptions
from app.models.product import Product, ProductVariant
from app.schemas.product import ProductCreate, ProductUpdate, VariantCreate



async def get_products(
    session: AsyncSession,
    page: int,
    limit: int,
    category_id: int | None,
    min_price: float | None,
    max_price: float | None,
    search: str | None
):
    query = (
        select(Product)
        .join(Product.variants)
        .options(selectinload(Product.variants))
    )

    if category_id:
        query = query.where(Product.category_id == category_id)

    if search:
        query = query.where(Product.name.ilike(f"%{search}%"))

    if min_price is not None:
        query = query.where(ProductVariant.price >= min_price)

    if max_price is not None:
        query = query.where(ProductVariant.price <= max_price)

    count_query = select(func.count()).select_from(query.subquery())
    total_result = await session.execute(count_query)
    total = total_result.scalar_one()

    query = query.offset((page - 1) * limit).limit(limit)

    result = await session.execute(query)
    products = result.scalars().unique().all()

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "pages": (total + limit - 1) // limit,
        "items": products
    }


async def get_product(
    product_id: int,
    session: AsyncSession 
):
    result = await session.execute(
        select(Product)
        .where(Product.id == product_id)
        .options(selectinload(Product.variants))
    )
    product = result.scalar_one_or_none()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


async def create_product(
    data: ProductCreate,
    session: AsyncSession 
):
    product = Product(
        name=data.name,
        description=data.description,
        category_id=data.category_id,
        is_active=True
    )

    session.add(product)
    await session.flush()  # get product.id
    await session.commit()
    await session.refresh(product)

    return product


async def update_product(
    product_id: int,
    data: ProductUpdate,
    session: AsyncSession 
):
    result = await session.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if data.name is not None:
        product.name = data.name

    if data.description is not None:
        product.description = data.description

    if data.category_id is not None:
        product.category_id = data.category_id

    if data.is_active is not None:
        product.is_active = data.is_active

    await session.commit()
    await session.refresh(product)

    return product


async def delete_product(
    product_id: int,
    session: AsyncSession 
):
    result = await session.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.is_active = False

    await session.commit()

    return {"message": "Product deactivated"}


async def add_variant(
    product_id: int,
    data: VariantCreate,
    session: AsyncSession 
    ):
    result = await session.execute(
        select(Product).where(Product.id == product_id)
    )
    product = result.scalar_one_or_none()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    variant = ProductVariant(
        product_id=product.id,
        size=data.size,
        color=data.color,
        price=data.price,
        quantity_in_stock=data.quantity_in_stock
    )

    session.add(variant)
    await session.commit()
    await session.refresh(variant)

    return variant


async def delete_variant(
    variant_id: int,
    session: AsyncSession 
):
    result = await session.execute(
        select(ProductVariant).where(ProductVariant.id == variant_id)
    )
    variant = result.scalar_one_or_none()

    if not variant:
        raise HTTPException(status_code=404, detail="Variant not found")

    await session.delete(variant)
    await session.commit()

    return {"message": "Variant deleted"}


async def get_product_by_id(id: int, session: AsyncSession):
    result = await session.execute(
        select(Product).where(Product.id == id)
    )

    return result.scalar_one_or_none()



UPLOAD_DIR = "/app/admin/uploads/images"
os.makedirs(UPLOAD_DIR, exist_ok=True)
async def upload_product_image(
        product_id: int, 
        file: UploadFile , 
        db: AsyncSession ,
        upload_dir= UPLOAD_DIR
        ): 
        # create a unique filename
        file_ext = file.filename.split(".")[-1]
        file_name = f"{uuid4()}.{file_ext}"
        file_path = os.path.join(upload_dir, file_name)

        # save the file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # update product in DB
        result = await db.execute(select(Product).where(Product.id == product_id))
        product = result.scalar_one_or_none()
        if not product:
            return httpexceptions.product_not_found

        product.image_url = file_path
        db.add(product)
        await db.commit()
        await db.refresh(product)

        return {"message": "Image uploaded", "image_url": file_path}    