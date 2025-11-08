from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from datetime import date


def table_for_user_keyb(
    table_id: int, user_id: int, date_for: date
) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Удалить", callback_data=f"delete_{table_id}_{user_id}_{date_for}")
    kb.button(text="В главное меню", callback_data="main")
    kb.adjust(1)
    return kb.as_markup()


def get_main_keyb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="В главное меню", callback_data="main")
    kb.adjust(1)
    return kb.as_markup()
