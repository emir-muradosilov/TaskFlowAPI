from fastapi import FastAPI

from contextlib import asynccontextmanager
import logging
import sys
from app.core.logger import logger
from app.db.init_roles import create_default_roles
from app.db.database import AsyncSessionLocal  

#Подключение Logging
logger.info("App started")

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncSessionLocal() as db:
        try:
            await create_default_roles(db)
            await db.commit()
        except Exception as e:
            await db.rollback()
            logger.error(f"Ошибка при создании ролей: {e}")
            raise
    yield


# Инициализация FastAPI
app = FastAPI(lifespan=lifespan, debug = True)



# Импорт urls
from app.api.urls import router
from app.api.user import router as user_router
app.include_router(router)
app.include_router(user_router)





if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main:app', host = '127.0.0.10', port = 8083, reload = True)
    #uvicorn app.main:app --reload




