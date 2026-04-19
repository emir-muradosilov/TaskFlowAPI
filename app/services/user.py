from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.repositories.user import UserRepository
from app.core.security import hash_password, verify_password
from app.repositories.role import RoleRepository


class UserService:

    def __init__(self, user : UserRepository):
        self.user = user


    async def register_user(self, user_data: UserCreate) -> UserResponse:

        hashed_password = hash_password(user_data.password)

        role_repo = RoleRepository(self.user.db)
        role = await role_repo.get_role_by_name('user')

        if not role:
            raise ValueError('Default role not found')

        user = await self.user.create_user(
            email = user_data.email,
            hashed_password = hashed_password,
            role_id = role.id
        )
        return user


    async def authenticate_user(self, user_data : UserLogin):

        user = await self.user.get_user_by_email(user_data.email)

        if not user:
            return None
        
        if not verify_password(user_data.password, user.hashed_password):
            return None
        
        return user
        
    




