__all__ = [
    "get_start_keyb",
    "table_for_user_keyb",
    "get_admin_panel_keyb",
    "get_admin_cancel_panel_keyb",
    "get_main_keyb",
]

from app.bot.keyboards.start_router_keyb import get_start_keyb
from app.bot.keyboards.table_for_user_keyb import table_for_user_keyb, get_main_keyb
from app.bot.keyboards.admin_panel_keyb import (
    get_admin_panel_keyb,
    get_admin_cancel_panel_keyb,
)
