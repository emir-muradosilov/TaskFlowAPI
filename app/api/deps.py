from fastapi import Depends, HTTPException, status, Header
from typing import Annotated
import jose
from app.core.security import decode_access_token
from app.repositories.user import UserRepository
from app.db.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession


async def get_current_user(
        authorization: Annotated[str | None, Header()] = None,
        db: AsyncSession = Depends(get_db),
        ):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Not authenticated')

    token = authorization.split(' ')[1]                       
    payload = decode_access_token(token)
    email = payload.get('sub')

    if not email:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token')

    user_repo = UserRepository(db)
    user = await user_repo.get_user_by_email(email)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found')

    return user