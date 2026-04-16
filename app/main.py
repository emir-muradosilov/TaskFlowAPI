from fastapi import FastAPI
import logging
import sys
from app.core.logger import logger



# Инициализация FastAPI
app = FastAPI(debug = True)

#Подключение Logging
logger.info("App started")


# Импорт urls
from app.api.urls import router
from app.api.user import router as user_router
app.include_router(router)
app.include_router(user_router)





if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main:app', host = '127.0.0.10', port = 8083, reload = True)
    #uvicorn app.main:app --reload




