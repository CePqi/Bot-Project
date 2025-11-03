from typing import Any, Callable, Awaitable, Dict
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
import logging
from app.core.models import db_helper


class MiddlewareOwn(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message | CallbackQuery, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: Dict[str, Any],
    ):
        async with db_helper.factory() as session:
            logging.info("Получение сессии из мидлвара")
            self.set_session(data, session)
            try:
                result = await handler(event, data)
                await self.handle(session)
                return result
            except Exception as e:
                logging.error(e)
                await session.rollback()
                raise e
            finally:
                await session.close()

    def set_session(self, data: Dict[str, Any], session: AsyncSession) -> None:
        raise NotImplementedError("Этот метод должен быть реализован в подклассах.")

    async def handle(self, session: AsyncSession) -> None:
        pass
