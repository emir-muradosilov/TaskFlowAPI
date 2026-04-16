
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.core.config import Settings


config_db = Settings()

async_engine = create_async_engine(
    config_db.database_url,
    echo = False,
    )

AsyncSessionLocal = async_sessionmaker[AsyncSession](async_engine, expire_on_commit=False)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

