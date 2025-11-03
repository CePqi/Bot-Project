import logging
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton
from app.config import settings


def get_start_keyb(id_client: int):
    kb = InlineKeyboardBuilder()
    kb.button(text="Забронировать столик")
    kb.button(text="Мои брони")
    kb.button(text="О нас")

    if isinstance(id_client, int):
        if id_client in settings.ADMIN_ID:
            logging.info(
                f"Пользователь с айди {id_client} получил доступ к админ панели"
            )
            kb.button(text="Админ панель")
            return kb.as_markup()
    else:
        logging.error("Айди клиента был передан не типом int")
        raise TypeError(
            "Айди клиента был передан не типом int, пожалуйста передайте корректный тип айди"
        )
    return kb.as_markup()
