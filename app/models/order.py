from sqlalchemy import ForeignKey, Float, String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base

class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    total_price: Mapped[float] = mapped_column(Float, default=50)
    status: Mapped[str] = mapped_column(String, default="Pending")

    items: Mapped[list["OrderItem"]] = relationship("OrderItem", cascade="all, delete")


class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    variants_id: Mapped[int] = mapped_column(ForeignKey("product_variants.id"))

    product_name: Mapped[str] = mapped_column(String)
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    price: Mapped[float] = mapped_column(Float)