import logging

from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from app.config import settings


def get_start_keyb(id_client: int) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Забронировать столик", callback_data="book_a_table")
    kb.button(text="Мои брони", callback_data="my_orders")
    kb.button(text="О нас", callback_data="about_us")
    if isinstance(id_client, int):
        if id_client in settings.ADMIN_ID:
            logging.info(
                f"Пользователь с айди {id_client} получил доступ к админ панели"
            )
            kb.button(text="Админ панель", callback_data="admin_panel")
            kb.adjust(1)
            return kb.as_markup()
    else:
        logging.error("Айди клиента был передан не типом int")
        raise TypeError(
            "Айди клиента был передан не типом int, пожалуйста передайте корректный тип айди"
        )
    kb.adjust(1)
    return kb.as_markup()
