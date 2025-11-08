__all__ = [
    "start_router",
    "book_a_table_router",
    "get_count_handler",
    "get_return_calendar",
    "get_time_for_table",
    "get_final_tables",
    "get_final_window",
    "table_for_user_router",
    "about_us_router",
    "admin_panel_router",
]

from app.bot.routers.start_router import router as start_router
from app.bot.routers.table_for_user_router import router as table_for_user_router
from app.bot.routers.about_us_router import router as about_us_router
from app.bot.routers.admin_panel_router import router as admin_panel_router
from app.bot.routers.book_a_table_router import (
    router as book_a_table_router,
    get_count_handler,
    get_return_calendar,
    get_time_for_table,
    get_final_tables,
    get_final_window,
)
