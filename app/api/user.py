
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.services.user import UserService
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.core.security import create_access_token
from app.api.deps import get_current_user, get_current_admin_user
from app.models.user import User


router = APIRouter(prefix='/auth', tags=['auth'])


@router.post('/register', response_model=UserResponse)
async def register(user_data:UserCreate, db:AsyncSession=Depends(get_db))->UserResponse:

    user_repository = UserRepository(db)
    user_service = UserService(user_repository)

    user = await user_service.register_user(user_data)

    return UserResponse(
    email=user.email,
    is_active=user.is_active
    )


@router.post('/login')
async def login(user_data:UserLogin, db:AsyncSession=Depends(get_db)):
    
    user_repository = UserRepository(db)
    user_service = UserService(user_repository)

    login_result = await user_service.authenticate_user(user_data)

    if not login_result or login_result == False:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
    data = {
        'sub': login_result.email
    }
    
    access_token = create_access_token(data)
    
    return {
        'access_token': access_token,
        'token_type':'bearer',
            }


@router.get('/user/me', response_model=UserResponse)
async def get_me(current_user = Depends(get_current_user)):
    return UserResponse(
        email=current_user.email,
        is_active=current_user.is_active,
    )


@router.get('/admin-only')
async def admin_only(current_user:User = Depends(get_current_admin_user)):
    return {'message':'You are Admin. Welcome'}




