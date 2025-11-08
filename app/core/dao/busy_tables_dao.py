import logging
from datetime import date, timedelta
from typing import List, Optional, Tuple
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.core.dao.base_dao import BaseDAO
from app.core.models import BusyTable
from sqlalchemy import select, func, case


class BusyTableDao(BaseDAO[BusyTable]):
    model = BusyTable

    @classmethod
    async def find_all_table_id_by_data(
        cls, session_without_commit: AsyncSession, date_for: date
    ) -> List[int]:
        try:
            logging.info("Нахождение столов по дате")
            exm = select(cls.model.table_id).where(cls.model.data == date_for)
            res = await session_without_commit.execute(exm)
            logging.info("Все айди были найдены")
            return res.scalars().all()
        except SQLAlchemyError as e:
            logging.error(e)
            raise e

    @classmethod
    async def get_all_tables_by_user_id(
        cls, session_without_commit: AsyncSession, user_id: int
    ) -> List[BusyTable] | None:
        try:
            logging.info("Нахождение столов по для пользователя")
            exm = (
                select(cls.model)
                .options(selectinload(cls.model.table))
                .where(cls.model.user_id == user_id)
                .order_by(cls.model.data.asc())
            )
            res = await session_without_commit.execute(exm)
            result = res.scalars().all()
            if result:
                return result
            logging.info("Столы не были найдены")
            return None

        except SQLAlchemyError as e:
            logging.error(e)
            raise e

    @classmethod
    async def find_total_orders_by_time(
        cls, session_without_commit: AsyncSession
    ) -> Optional[Tuple[int, int]]:
        try:
            exm = select(
                func.count().label("total_orders"),
                func.sum(
                    case(
                        (cls.model.created_at >= func.now() - timedelta(days=1), 1),
                        else_=0,
                    )
                ).label("total_orders_by_one_day"),
            )
            result = await session_without_commit.execute(exm)
            return result.first()
        except SQLAlchemyError as e:
            logging.error(e)
            raise e
