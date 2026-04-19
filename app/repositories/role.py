from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from app.models.role import Role

class RoleRepository:

    def __init__(self, db:AsyncSession):
        self.db = db



    async def create_role(self, name:str, description:str|None=None) -> Role:
        role = Role(name = name, description = description)

        self.db.add(role)
        await self.db.commit()
        await self.db.refresh(role)
        return role


    async def get_role_by_name(self, name:str) -> Role|None:
        stmt = select(Role).where(Role.name == name)
        role = await self.db.scalar(stmt)
        return role




