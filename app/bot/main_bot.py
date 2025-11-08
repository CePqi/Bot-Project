from app.bot.bot_depend import dp
from app.core.middlewars import MiddlewareWithCommit, MiddlewareWithoutCommit
from app.bot.routers import (
    start_router,
    get_count_handler,
    book_a_table_router,
    get_return_calendar,
    get_time_for_table,
    get_final_tables,
    get_final_window,
    table_for_user_router,
    about_us_router,
    admin_panel_router,
)
from aiogram_dialog import Dialog, setup_dialogs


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
    dp.include_router(about_us_router)
    dp.include_router(admin_panel_router)


async def start_bot():
    dp.update.middleware.register(MiddlewareWithCommit())
    dp.update.middleware.register(MiddlewareWithoutCommit())
    await register_routers()
    setup_dialogs(dp)
    pass
