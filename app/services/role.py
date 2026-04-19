from app.schemas.role import RoleCreate
from app.repositories.role import RoleRepository


class RoleService:
    
    def __init__(self, role_repo:RoleRepository):
        self.role_repo = role_repo

    
    async def create_role(self, data:RoleCreate):
        checkout_role = await self.role_repo.get_role_by_name(data.name)

        if checkout_role:
            return None
        
        role = await self.role_repo.create_role(name= data.name, description=data.description)
        return role







