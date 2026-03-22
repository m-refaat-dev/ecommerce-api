from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_session
from app.services.user import get_user_by_id, get_user_by_email, create_user
from app.schemas.user import UserCreate, UserPublic

from typing import Annotated
from app.core.deps import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import verify_password, create_access_token

from app.models.user import User

router = APIRouter()

@router.post("/sign-up", status_code=status.HTTP_201_CREATED, response_model=UserPublic)
async def create_new_user(
    user_data: UserCreate, 
    session: AsyncSession = Depends(get_session)
):
    """
    Create a new user.
    """
    user = await get_user_by_email(user_data.email, session)
    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this username already exists.",
        )
    
    new_user = await create_user(user_data, session)
    return new_user

@router.get("/{user_id}", response_model=UserPublic)
async def get_user_details(
    user_id: int,
    session: AsyncSession = Depends(get_session)
):
    """
    Get details for a specific user by ID.
    """
    user = await get_user_by_id(user_id, session)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found.",
        )
    return user

@router.get("/my_session/", response_model=UserPublic)
async def read_user_me(
        current_user: Annotated[User, Depends(get_current_user)]):
    return current_user

@router.post("/login", response_model=dict)
async def login_for_access_token(
        form_data: OAuth2PasswordRequestForm = Depends(), 
        session: AsyncSession = Depends(get_session)):
    user = await get_user_by_email(form_data.username, session)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.id})
    return {"access_token": access_token, "token_type": "bearer"}