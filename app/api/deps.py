from fastapi import Depends, HTTPException, status, Header
from typing import Annotated
import jose
from app.core.security import decode_access_token
from app.repositories.user import UserRepository
from app.db.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession


from fastapi import Depends, HTTPException, status, Header
from app.core.security import decode_access_token
from app.repositories.user import UserRepository
from app.db.database import get_db


from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db=Depends(get_db),
):
    token = credentials.credentials

    payload = decode_access_token(token)
    email = payload.get("sub")

    user_repo = UserRepository(db)
    user = await user_repo.get_user_by_email(email)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


async def get_current_admin_user(
    current_user = Depends(get_current_user)
):

    if not current_user.role or current_user.role.name != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Incorrect role')
    return current_user
    