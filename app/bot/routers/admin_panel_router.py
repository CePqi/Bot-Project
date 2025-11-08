from aiogram import Router, F
from aiogram.types import CallbackQuery
from app.bot.keyboards import get_admin_panel_keyb, get_admin_cancel_panel_keyb
from app.core.dao import UserDao, BusyTableDao

router = Router()


@router.callback_query(F.data == "admin_panel")
async def admin_panel_handler(callback_data: CallbackQuery) -> None:
    text = "Вы получили доступ к админ панели"
    new_text = "Выберите один из вариантов: "
    await callback_data.answer(text=text)
    await callback_data.message.edit_text(
        text=new_text, reply_markup=get_admin_panel_keyb()
    )


@router.callback_query(F.data == "stats_of_users")
async def stats_of_users_handler(
    callback_data: CallbackQuery, session_without_commit
) -> None:
    result = await UserDao.find_total_users_by_time(session_without_commit)

    text = (
        "📊 <b>Статистика пользователей</b>\n\n"
        f"📅 Новых пользователей за день: <b>{result.total_users_by_one_day}</b>\n"
        f"🗓 Новых пользователей за неделю: <b>{result.total_users_by_one_week}</b>\n"
        f"📆 Новых пользователей за месяц: <b>{result.total_users_by_one_month}</b>\n"
        f"👥 Всего пользователей: <b>{result.total_users}</b>"
    )
    await callback_data.message.edit_text(
        text=text, reply_markup=get_admin_cancel_panel_keyb()
    )


@router.callback_query(F.data == "stats_of_orders")
async def stats_of_orders_handler(
    callback_data: CallbackQuery, session_without_commit
) -> None:
    result = await BusyTableDao.find_total_orders_by_time(session_without_commit)

    text = (
        f"📅 Новых бронирований за день: <b>{result.total_orders_by_one_day}</b>\n"
        f"👥 Всего бронирований: <b>{result.total_orders}</b>"
    )

    await callback_data.message.edit_text(
        text=text, reply_markup=get_admin_cancel_panel_keyb()
    )
