from app.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import delete, insert, select, update
from app.repositories.role import RoleRepository
#from app.core.security import
from app.models.role import Role
from sqlalchemy.orm import selectinload


class UserRepository:

    def __init__(self, db:AsyncSession):
        self.db = db



    async def create_user(self, email:str, hashed_password:str, role_id:int) -> User|None:

        user = User(
            email = email,
            hashed_password=hashed_password,
            role_id = role_id,
            is_active=True,
        )

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

        

    async def get_user_by_email(self, email: str) -> User|None:
        stmt = (select(User).where(User.email == email).options(selectinload(User.role)))
        user = await self.db.scalar(stmt)
        return user