from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.config import settings


class DataBaseHelper:
    def __init__(self, url: str, echo: bool = False):
        self.engine = create_async_engine(url=url, echo=echo)
        self.factory = async_sessionmaker(
            bind=self.engine, autocommit=False, expire_on_commit=False
        )


db_helper = DataBaseHelper(url=settings.get_db_url)
