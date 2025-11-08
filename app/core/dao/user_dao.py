from datetime import timedelta
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.dao.base_dao import BaseDAO
from app.core.models import Users
import logging


class UserDao(BaseDAO[Users]):
    model = Users

    @classmethod
    async def find_total_users_by_time(cls, session_without_commit: AsyncSession):
        try:
            exm = select(
                func.count().label("total_users"),
                func.count(
                    cls.model.created_at >= func.now() - timedelta(days=1)
                ).label("total_users_by_one_day"),
                func.count(
                    cls.model.created_at >= func.now() - timedelta(days=7)
                ).label("total_users_by_one_week"),
                func.count(
                    cls.model.created_at >= func.now() - timedelta(days=30)
                ).label("total_users_by_one_month"),
            )
            result = await session_without_commit.execute(exm)
            return result.first()
        except SQLAlchemyError as e:
            logging.error(e)
            raise e
