# noqa: CPY001
import datetime as dt
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from backend.src.core import settings

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
)

async_session_factory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_factory() as session:
        yield session


async def close_database() -> None:
    await engine.dispose()


def get_current_time() -> dt.datetime:
    return dt.datetime.now(tz=settings.TIMEZONE)


def to_camel_case(alias: str) -> str:
    return alias[0].lower() + alias[1:].replace("_", "")
