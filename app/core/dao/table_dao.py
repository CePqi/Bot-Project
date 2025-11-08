from typing import Optional
from sqlalchemy.exc import SQLAlchemyError
import logging
from app.core.dao.base_dao import BaseDAO
from app.core.models import Table
from sqlalchemy import select


class TableDao(BaseDAO[Table]):
    model = Table

    @classmethod
    async def find_floor_by_table_id(cls, session, table_id: int) -> Optional[Table]:
        try:
            exm = select(cls.model.floor).where(cls.model.id == table_id)
            result = await session.execute(exm)
            return result.scalar_one_or_none()
        except SQLAlchemyError as e:
            logging.error(e)
            raise e
