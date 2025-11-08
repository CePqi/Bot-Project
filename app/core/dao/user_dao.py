from datetime import timedelta
from typing import Optional, Tuple
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, case
from app.core.dao.base_dao import BaseDAO
from app.core.models import Users
import logging


class UserDao(BaseDAO[Users]):
    model = Users

    @classmethod
    async def find_total_users_by_time(
        cls, session_without_commit: AsyncSession
    ) -> Optional[Tuple[int, int, int, int]]:
        try:
            exm = select(
                func.count().label("total_users"),
                func.sum(
                    case(
                        (cls.model.created_at >= func.now() - timedelta(days=1), 1),
                        else_=0,
                    )
                ).label("total_users_by_one_day"),
                func.sum(
                    case(
                        (cls.model.created_at >= func.now() - timedelta(days=7), 1),
                        else_=0,
                    )
                ).label("total_users_by_one_week"),
                func.sum(
                    case(
                        (cls.model.created_at >= func.now() - timedelta(days=30), 1),
                        else_=0,
                    )
                ).label("total_users_by_one_month"),
            )
            result = await session_without_commit.execute(exm)
            return result.first()
        except SQLAlchemyError as e:
            logging.error(e)
            raise e
