from typing import Any, Dict
from .own_middlewar import MiddlewareOwn
from sqlalchemy.ext.asyncio import AsyncSession


class MiddlewareWithoutCommit(MiddlewareOwn):
    def set_session(self, data: Dict[str, Any], session: AsyncSession) -> None:
        data["session_without_commit"] = session

    async def handle(self, session: AsyncSession) -> None:
        await session.commit()


class MiddlewareWithCommit(MiddlewareOwn):
    def set_session(self, data: Dict[str, Any], session: AsyncSession) -> None:
        data["session_with_commit"] = session
