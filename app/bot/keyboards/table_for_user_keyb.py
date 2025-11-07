from aiogram.utils.keyboard import InlineKeyboardBuilder


def table_for_user_keyb():
    kb = InlineKeyboardBuilder()
    kb.button(text="В главное меню", callback_data="main")
    kb.adjust(1)
    return kb.as_markup()
