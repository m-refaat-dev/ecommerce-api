from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.db.database import engine, Base
from app.routers import product, category, review, user, order


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


app.include_router(product.router, prefix="/product", tags=["Product"])
app.include_router(category.router, prefix="/category", tags=["Category"])
app.include_router(review.router, prefix="/review", tags=["Review"])
app.include_router(user.router, prefix="/user", tags=["User"]) 
app.include_router(order.router, prefix="/order", tags=["Order"]) 