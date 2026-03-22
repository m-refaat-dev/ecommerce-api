from sqlalchemy import String, Boolean, ForeignKey, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

from app.db.database import Base


if TYPE_CHECKING:
    from .category import Category
    from .review import Review


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    image_url: Mapped[str] = mapped_column(String, nullable=True)

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    category: Mapped["Category"] = relationship("Category", back_populates="products")

    reviews: Mapped[list["Review"]] = relationship(
        "Review", 
        back_populates="product", 
        cascade="all, delete-orphan"
    )

    variants: Mapped[list["ProductVariant"]] = relationship(
        "ProductVariant",
        back_populates="product",
        cascade="all, delete"
    )


class ProductVariant(Base):
    __tablename__ = "product_variants"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))

    size: Mapped[str] = mapped_column(String)
    color: Mapped[str] = mapped_column(String)

    price: Mapped[float] = mapped_column(Float)
    quantity_in_stock: Mapped[int] = mapped_column(Integer)

    product: Mapped["Product"] = relationship("Product", back_populates="variants")