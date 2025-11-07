from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup
from sqlalchemy.ext.asyncio import AsyncSession

from app.bot.keyboards import table_for_user_keyb
from app.core.dao import BusyTableDao

router = Router()


@router.callback_query(F.data == "my_orders")
async def my_orders(
    callback_query: CallbackQuery, session_without_commit: AsyncSession
):
    await callback_query.answer(text="Ваши брони: ")
    models = await BusyTableDao.get_all_tables_by_user_id(
        session_without_commit, user_id=callback_query.from_user.id
    )
    for model in models:

        text = (
            f"Table: {model.table.name}\n"
            f"Description {model.table.location}\n"
            f"Floor: {model.table.floor}\n"
            f"Date: {model.data}\n"
            f"Time: {model.table.start_time}:00 - {model.table.end_time}:00\n"
            f"People: {model.table.max_seats}"
        )
        await callback_query.message.answer(
            text=text, reply_markup=table_for_user_keyb()
        )
