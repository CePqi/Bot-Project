from aiogram import Bot, Dispatcher
from app.core.middlewars import MiddlewareWithCommit, MiddlewareWithoutCommit
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from app.config import settings
from app.bot.routers import (
    start_router,
    get_count_handler,
    book_a_table_router,
    get_return_calendar,
    get_time_for_table,
    get_final_tables,
    get_final_window,
    table_for_user_router,
)
from aiogram_dialog import Dialog, setup_dialogs


bot = Bot(settings.TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=MemoryStorage())

dialog = Dialog(
    get_count_handler(),
    get_return_calendar(),
    get_time_for_table(),
    get_final_tables(),
    get_final_window(),
)


async def register_routers() -> None:
    dp.include_router(start_router)
    dp.include_router(book_a_table_router)
    dp.include_router(dialog)
    dp.include_router(table_for_user_router)


async def start_bot():
    dp.update.middleware.register(MiddlewareWithCommit())
    dp.update.middleware.register(MiddlewareWithoutCommit())
    await register_routers()
    setup_dialogs(dp)
    pass
