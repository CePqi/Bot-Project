from aiogram import Router, F
from aiogram.types import CallbackQuery
from app.bot.keyboards import get_main_keyb

router = Router()


@router.callback_query(F.data == "about_us")
async def about_us_callback(callback_data: CallbackQuery) -> None:
    text = (
        "🍷 <b>Добро пожаловать в ресторан «Gourmet House»!</b>\n\n"
        "Мы — уютное место, где каждый гость чувствует себя особенным. "
        "Наши повара готовят блюда европейской и авторской кухни, "
        "а атмосфера сочетает комфорт, стиль и вкус к жизни.\n\n"
        "🏡 <b>Что мы предлагаем:</b>\n"
        "• Бронирование столиков онлайн 🪑\n"
        "• Индивидуальный подход к каждому гостю 💬\n"
        "• Праздничные залы и живая музыка 🎶\n"
        "• Меню из свежих и качественных продуктов 🥗\n\n"
        "⏰ Время работы: ежедневно с 10:00 до 23:00\n"
        "Спасибо, что выбираете нас ❤️"
    )

    await callback_data.message.edit_text(text=text, reply_markup=get_main_keyb())
