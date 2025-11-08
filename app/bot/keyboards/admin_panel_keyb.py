from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_admin_panel_keyb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Статистика пользователей", callback_data="stats_of_users")
    kb.button(text="Статистика бронирований", callback_data="stats_of_orders")
    kb.button(text="В меню", callback_data="main")
    kb.adjust(2)
    return kb.as_markup()


def get_admin_cancel_panel_keyb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Назад", callback_data="admin_panel")
    kb.button(text="В меню", callback_data="main")
    kb.adjust(2)
    return kb.as_markup()
