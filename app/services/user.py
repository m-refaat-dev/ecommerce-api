from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password

async def create_user(user_data: UserCreate, session: AsyncSession) -> User:
    """
    Creates a new user in the database.
    """
    # Hash the user's password before storing it
    password = hash_password(user_data.password)
    
    # Create a User instance, excluding the plain password and including the hashed one
    user_dict = user_data.model_dump(exclude={"password"})
    db_user = User(**user_dict, hashed_password=password)
    
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    
    return db_user

async def get_user_by_id(user_id: int, session: AsyncSession) -> User | None:
    """
    Retrieves a user by their ID.
    """
    statement = select(User).where(User.id == user_id)
    result = await session.execute(statement)
    return result.scalar_one_or_none()

async def get_user_by_email(email: str, session: AsyncSession) -> User | None:
    """
    Retrieves a user by their username.
    """
    statement = select(User).where(User.email == email)
    result = await session.execute(statement)
    return result.scalar_one_or_none()