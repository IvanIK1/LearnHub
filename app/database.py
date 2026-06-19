
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.config import get_settings

settings = get_settings()

DATABASE_URL = (
    f"postgresql+asyncpg://{settings.DB_USER}:{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
)

async_engine = create_async_engine(url= DATABASE_URL , echo = True)
async_fastory = async_sessionmaker(async_engine, class_= AsyncSession , expire_on_commit=False)

async def get_session():
    async with async_fastory() as session :
        yield session


SessionDep = Annotated[AsyncSession ,  Depends(get_session)]
