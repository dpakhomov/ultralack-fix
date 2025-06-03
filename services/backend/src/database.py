from collections.abc import AsyncGenerator
from datetime import datetime

from sqlalchemy import exc
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine
)

from sqlalchemy import create_engine
from sqlalchemy import func
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# create config.py to read settings from .env or environment and manage them, then:
#   from config import settings
#   DATABASE_URL = settings.get_db_url()
DATABASE_URL = 'postgresql+psycopg://{dbuser}:{dbpassword}@{server}/{dbname}'

# engine = create_engine(DATABASE_URL)
# SessionLocal = sessionmaker(bind=engine)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    engine = create_async_engine(DATABASE_URL)  # settings.DATABASE_URL
    factory = async_sessionmaker(engine)
    with factory() as session:
        try:
            yield session
            await session.commit()
        except exc.SQLAlchemyError as error:
            await session.rollback()
            raise


class Base(DeclarativeBase):
    __abstract__ = True

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())
