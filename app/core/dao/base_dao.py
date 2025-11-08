from typing import TypeVar, Generic, Type, Optional, List
from pydantic import BaseModel
from sqlalchemy import select, delete
import logging
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.models import Base


T = TypeVar("T", bound=Base)


class BaseDAO(Generic[T]):
    model: Type[T]

    @classmethod
    async def find_one_or_none(
        cls, session_without_commit: AsyncSession, filters: BaseModel
    ) -> Optional[T]:
        logging.info("Нахождение значения поля по фильтрам")
        try:
            exm = select(cls.model).filter_by(**filters.model_dump())
            result = await session_without_commit.execute(exm)
            logging.info(f"Поля были найдены")
            return result.scalar_one_or_none()
        except SQLAlchemyError as e:
            logging.error("Ошибка при нахождении поля по фильтрам")
            raise e

    @classmethod
    async def find_all(cls, session_without_commit: AsyncSession, filters: BaseModel):
        logging.info("Нахождение значения всех полей по фильтрам")
        try:
            exm = select(cls.model).filter_by(**filters.model_dump())
            result = await session_without_commit.execute(exm)
            logging.info(f"Поля были найдены")
            return result.scalars().all()
        except SQLAlchemyError as e:
            logging.error("Ошибка при нахождении полей по фильтрам")
            raise e

    @classmethod
    async def delete_field_by_filters(
        cls, session_with_commit: AsyncSession, filters: BaseModel
    ) -> None:
        logging.info(f"Удаление поля в таблице {cls.model.__name__}")
        try:
            exm = delete(cls.model).filter_by(**filters.model_dump())
            await session_with_commit.execute(exm)
            logging.info(f"Поле из таблицы {cls.model.__name__} было удалено")
        except SQLAlchemyError as e:
            await session_with_commit.rollback()
            logging.error("Ошибка при удалении поля ")
            raise e

    @classmethod
    async def create_field_by_filters(
        cls, session_with_commit: AsyncSession, filters: BaseModel
    ) -> None:
        logging.info(f"Добавление нового поля в {cls.model.__name__}")
        try:
            session_with_commit.add(cls.model(**filters.model_dump()))
            logging.info("Новое поле было добавлено")
        except SQLAlchemyError as e:
            await session_with_commit.rollback()
            logging.error("Ошибка при добавления поля ")
            raise e

    @classmethod
    async def find_by_id(
        cls, session_with_commit: AsyncSession, id_a: int
    ) -> Optional[T]:
        logging.info("Нахождение по айди")
        try:
            exm = select(cls.model).where(cls.model.id == id_a)
            result = await session_with_commit.execute(exm)
            return result.scalar_one_or_none()
        except SQLAlchemyError as e:
            logging.error("Ошибка при добавления поля ")
            raise e
