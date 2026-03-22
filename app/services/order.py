from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from sqlalchemy.orm import selectinload, join

from .. import httpexceptions
from ..models.cart import Cart, CartItem
from ..models.order import Order, OrderItem
from ..models.user import User
from ..models.product import ProductVariant, Product



async def get_or_create_cart(db: AsyncSession, user_id: int):
    cart = await db.get(Cart, user_id)

    if cart:
        return cart


    cart = Cart(user_id=user_id)
    db.add(cart)
    await db.commit()
    await db.flush()
    return cart


async def add_to_cart(
        db: AsyncSession,   
        variants_id: int,
        quantity: int ,
        user= User
    ):
        cart = await get_or_create_cart(db, user.id)

        result = await db.execute(
            select(CartItem)
            .where(CartItem.cart_id == cart.id)
            .where(CartItem.variants_id == variants_id)
        )
        item = result.scalars().first()

        if item:
            item.quantity += quantity
        else:
            item = CartItem(
                cart_id=cart.id,
                variants_id=variants_id,
                quantity=quantity,
            )
            db.add(item)
            await db.flush()
            

        await db.commit()
        return {"message": "Added to cart"}

    
async def cart_items(
            db: AsyncSession,
            user= User,
        ):
        cart = await get_or_create_cart(db, user.id)
        stmt = (
            select(CartItem)
            .where(CartItem.cart_id == cart.id)
            .options(selectinload(CartItem.variants))
            )
        result = await db.execute(stmt)
        items = result.scalars().all()
        total = sum(
            item.variants.price * item.quantity
            for item in items
        )

        return {
            "items": items,
            "total": total
        }


async def checkout(
            db: AsyncSession,
            user= User,
            ):
        
        stmt = (
            select(Cart)
            .where(Cart.user_id == user.id)
            .options(
                selectinload(Cart.items)
                .selectinload(CartItem.variants)
                .selectinload(ProductVariant.product)
                
                )
            )
        result = await db.execute(stmt)
        cart = result.scalars().first()

        if not cart.items:
            raise httpexceptions.cart_empty()

        total_price = 0
        order = Order(user_id=user.id)
        db.add(order)
        await db.flush()

        for item in cart.items:
            price = item.variants.price
            total_price += price * item.quantity

            db.add(OrderItem(
                order_id=order.id,
                product_id=item.variants.product_id,
                variants_id=item.variants.id,
                product_name=item.variants.product.name,
                price=price,
                quantity=item.quantity
            ))

        order.total_price = total_price

        # clear cart
        await db.execute(delete(CartItem).where(CartItem.cart_id == cart.id))

        await db.commit()
        return {"message": "Order placed", "order_id": order.id}