from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])


@router.get('/')
async def index():
    return 'Hello world'