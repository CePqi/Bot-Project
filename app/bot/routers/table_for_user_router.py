import logging
from aiogram import Router, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date
from app.api.router import rabbit_settings
from app.bot.keyboards import table_for_user_keyb
from app.config import broker
from app.core.dao import BusyTableDao
from app.bot.schemas import DeleteFieldBusyTableForm

router = Router()


@router.callback_query(F.data == "my_orders")
async def my_orders(
    callback_query: CallbackQuery, session_without_commit: AsyncSession
) -> None:

    models = await BusyTableDao.get_all_tables_by_user_id(
        session_without_commit, user_id=callback_query.from_user.id
    )
    if not models:
        await callback_query.answer(text="На данный момент у вас нет броней")
        return
    user_id = callback_query.from_user.id
    await callback_query.answer(text="Ваши брони: ")
    for model in models:

        text = (
            "🍽 <b>Информация о бронировании</b>\n\n"
            f"📍 <b>Стол:</b> {model.table.name}\n"
            f"📝 <b>Описание:</b> {model.table.location}\n"
            f"🏢 <b>Этаж:</b> {model.table.floor}\n"
            f"📅 <b>Дата:</b> {model.data}\n"
            f"⏰ <b>Время:</b> {model.table.start_time}:00 – {model.table.end_time}:00\n"
            f"👥 <b>Количество персон:</b> {model.table.max_seats}"
        )
        table_id = model.table.id
        date_for = model.data
        await callback_query.message.answer(
            text=text,
            reply_markup=table_for_user_keyb(
                table_id=table_id, user_id=user_id, date_for=date_for
            ),
        )


@router.callback_query(F.data.startswith("delete_"))
async def delete_order(
    callback_query: CallbackQuery, session_with_commit: AsyncSession
) -> None:
    table_id, user_id, date_for = callback_query.data.split("_")[1:]
    year, month, day = list(map(lambda x: int(x), date_for.split("-")))

    await broker.publish(
        message=f"User: {user_id} deleted the reservation the table {table_id}, date: {date_for}",
        queue=rabbit_settings.FIRST_NAME_QUEUE,
        exchange=rabbit_settings.FIRST_NAME_EXCHANGE,
        routing_key=rabbit_settings.FIRST_ROUTING_KEY,
    )

    await BusyTableDao.delete_field_by_filters(
        session_with_commit,
        DeleteFieldBusyTableForm(
            user_id=int(user_id), table_id=int(table_id), data=date(year, month, day)
        ),
    )
    try:
        await callback_query.message.delete()
        await callback_query.answer("Бронь была удалена.")
    except TelegramBadRequest as e:
        logging.error("Ошибка удаления сообщения", e)
        await callback_query.answer(
            text="Извините, это сообщение уже не может быть удалено через кнопку"
        )
