from aiogram import Bot, Dispatcher
from app.core.middlewars import MiddlewareWithCommit, MiddlewareWithoutCommit
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from app.config import settings
from app.bot.routers import start_router

bot = Bot(settings.TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=MemoryStorage())


async def register_routers() -> None:
    dp.include_router(start_router)


async def start_bot():
    dp.update.middleware.register(MiddlewareWithCommit())
    dp.update.middleware.register(MiddlewareWithoutCommit())
    await register_routers()
    pass
