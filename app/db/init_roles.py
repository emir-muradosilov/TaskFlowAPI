from fastapi import HTTPException, status
from app.services.role import RoleService
from app.repositories.role import RoleRepository
from sqlalchemy.ext.asyncio import AsyncSession



async def create_default_roles(db:AsyncSession):

    role_repo = RoleRepository(db)

    roles = [
        {"name": "admin", "description": "Administrator"},
        {"name": "user", "description": "Regular user"},
    ]

    for role_data in roles:
        existing = await role_repo.get_role_by_name(role_data["name"])
        
        if not existing:
            await role_repo.create_role(**role_data)
    

