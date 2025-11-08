import logging
from datetime import timezone, timedelta
import datetime
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram_dialog import DialogManager, StartMode, Window

from app.api.router.broker_config import rabbit
from app.bot.fsm import FSM
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.kbd import (
    Group,
    Button,
    Cancel,
    Calendar,
    CalendarConfig,
    Back,
    ScrollingGroup,
    Select,
)
from app.config import broker
from app.bot.keyboards import get_start_keyb
from app.core.dao import TableDao, BusyTableDao
from app.bot.schemas import GetTablesBySeatsAndTime, BusyTableRegisterForm
from app.api.router import rabitmq_router, rabbit, rabbit_settings

router = Router()


async def cancel_logic(
    callback: CallbackQuery, button: Button, dialog_manager: DialogManager
):
    await callback.message.delete()
    await callback.message.answer(
        text="Вы отменили сценарий бронирования.",
        reply_markup=get_start_keyb(callback.from_user.id),
    )


@router.callback_query(F.data == "book_a_table")
async def book_a_table_handler(
    callback_query: CallbackQuery, dialog_manager: DialogManager
):
    await dialog_manager.start(state=FSM.count, mode=StartMode.RESET_STACK)


async def get_next_fsm(
    callback: CallbackQuery, button: Button, dialog_manager: DialogManager
):
    col = button.widget_id
    await callback.answer(text=f"Было выбрано {col} человек")
    dialog_manager.dialog_data["count_people"] = col
    await dialog_manager.next()


async def get_all_tables(dialog_manager: DialogManager, **kwargs):
    tables = dialog_manager.dialog_data["final_tables"]
    return {"tables": tables}


async def get_calendar_handler(
    callback: CallbackQuery,
    widget,
    dialog_manager: DialogManager,
    selected_date: datetime.date,
):
    dialog_manager.dialog_data["date"] = datetime.date(
        selected_date.year, selected_date.month, selected_date.day
    )
    await dialog_manager.next()
    pass


async def get_time_handler(
    callback: CallbackQuery, button: Button, dialog_manager: DialogManager
):
    count_people = dialog_manager.dialog_data["count_people"]
    session = dialog_manager.middleware_data.get("session_without_commit")
    time_start = int(button.widget_id.split("_")[0])
    time_end = int(button.widget_id.split("_")[1])
    date_for = dialog_manager.dialog_data["date"]
    tables = await TableDao.find_all(
        session,
        GetTablesBySeatsAndTime(
            max_seats=count_people, start_time=time_start, end_time=time_end
        ),
    )
    busy_tables = await BusyTableDao.find_all_table_id_by_data(
        session,
        date_for,
    )
    final_tables = []

    for table in tables:
        if table.id not in busy_tables:
            final_tables.append(table)

    if not tables or not final_tables:
        logging.info("Столы не были найдены под критерии")
        await callback.answer(text="Столы не были найдены")
        await dialog_manager.switch_to(FSM.count)

    dialog_manager.dialog_data["time_start"] = time_start
    dialog_manager.dialog_data["time_end"] = time_end
    dialog_manager.dialog_data["final_tables"] = final_tables

    await dialog_manager.next()


@router.callback_query(F.data == "book_a_table")
async def book_a_table_handler(
    callback_query: CallbackQuery, dialog_manager: DialogManager
):
    await dialog_manager.start(state=FSM.count, mode=StartMode.RESET_STACK)


def get_count_handler():
    return Window(
        Const("Пожалуйста, выберите количество человек"),
        Group(
            *[
                Button(text=Const(str(i)), id=str(i), on_click=get_next_fsm)
                for i in range(1, 7)
            ],
            Cancel(Const("Отмена"), on_click=cancel_logic),
            width=2,
        ),
        state=FSM.count,
    )


def get_return_calendar():
    return Window(
        Const("На какой день выбираем столик?"),
        Calendar(
            id="cal",
            on_click=get_calendar_handler,
            config=CalendarConfig(
                firstweekday=0,
                timezone=timezone(timedelta(hours=3)),
                min_date=datetime.date.today(),
            ),
        ),
        Back(Const("Вернуться назад")),
        Cancel(Const("Отмена"), on_click=cancel_logic),
        state=FSM.calendar,
    )


time_list = [
    "10:00-12:00",
    "12:00-14:00",
    "14:00-16:00",
    "16:00-18:00",
    "18:00-20:00",
]


def get_time_for_table():
    return Window(
        Const("Выберите время: "),
        Group(
            *[
                Button(
                    Const(time),
                    id=time.split("-")[0][:2] + "_" + time.split("-")[1][:2],
                    on_click=get_time_handler,
                )
                for time in time_list
            ],
            width=2,
        ),
        Back(Const("Вернутся назад")),
        Cancel(Const("Отмена"), on_click=cancel_logic),
        state=FSM.time,
    )


async def get_final_message(
    callback: CallbackQuery, widget, dialog_manager: DialogManager, table_id: str
):
    session = dialog_manager.middleware_data.get("session_without_commit")
    name_table = await TableDao.find_by_id(session, int(table_id))
    floor = await TableDao.find_floor_by_table_id(session, table_id=name_table.id)
    dialog_manager.dialog_data["name_table"] = name_table
    dialog_manager.dialog_data["floor"] = floor
    await dialog_manager.next()


def get_final_tables():
    return Window(
        Const("Выберите стол: "),
        ScrollingGroup(
            Select(
                Format("🪑 {item.name}\n📍 {item.location}, этаж {item.floor}"),
                id="final_tables",
                item_id_getter=lambda table: table.id,
                items="tables",
                on_click=get_final_message,
            ),
            width=1,
            height=1,
            id="scroll_final_tables",
        ),
        Cancel(Const("Отмена"), on_click=cancel_logic),
        Back(Const("Назад")),
        getter=get_all_tables,
        state=FSM.choose_table,
    )


async def get_final_text(dialog_manager: DialogManager, **kwargs):
    count_people = dialog_manager.dialog_data["count_people"]
    table = dialog_manager.dialog_data["name_table"]
    floor = dialog_manager.dialog_data["floor"]
    date_for = dialog_manager.dialog_data["date"]
    time_start = dialog_manager.dialog_data["time_start"]
    time_end = dialog_manager.dialog_data["time_end"]

    text = (
        f"👥 <b>Количество гостей:</b> {count_people}\n"
        f"🪑 <b>Стол:</b> {table.name}\n"
        f"📍 <b>Расположение:</b> {floor} этаж\n"
        f"📅 <b>Дата:</b> {date_for}\n"
        f"⏰ <b>Время:</b> {time_start}:00 — {time_end}:00"
    )
    return {"conf_text": text}


async def accept_logic(
    callback: CallbackQuery, button: Button, dialog_manager: DialogManager
):
    session = dialog_manager.middleware_data.get("session_with_commit")
    time_start = dialog_manager.dialog_data["time_start"]
    time_end = dialog_manager.dialog_data["time_end"]
    table_id = dialog_manager.dialog_data["name_table"].id
    date = dialog_manager.dialog_data["date"]
    user_id = callback.from_user.id
    await BusyTableDao.create_field_by_filters(
        session, BusyTableRegisterForm(user_id=user_id, table_id=table_id, data=date)
    )
    text = "Ваш заказ был обработан,\n" "Вы можете просмотреть ваши заказы в лобби"
    await broker.publish(
        message=f"Пользователь с айди {callback.from_user.id} зарезервировал стол под номером {table_id} на время {time_start}:00 — {time_end}:00 на дату {date}",
        queue=rabbit_settings.FIRST_NAME_QUEUE,
        exchange=rabbit_settings.FIRST_NAME_EXCHANGE,
        routing_key=rabbit_settings.FIRST_ROUTING_KEY,
    )
    await broker.publish(
        message=callback.from_user.id,
        queue=rabbit_settings.SECOND_QUEUE_FOR_SCHEDULER_LOGIC,
        exchange=rabbit_settings.FIRST_NAME_EXCHANGE,
        routing_key=rabbit_settings.SECOND_ROUTING_SCHEDULER_KEY,
    )
    await dialog_manager.done()
    await callback.message.edit_text(
        text=text, reply_markup=get_start_keyb(callback.from_user.id)
    )


def get_final_window():
    return Window(
        Format("Подтвердите заказ: \n\n{conf_text}"),
        Group(
            Button(Const("Подтвердить"), id="accept", on_click=accept_logic),
            Cancel(Const("Отмена"), on_click=cancel_logic),
            Back(Const("Назад")),
        ),
        getter=get_final_text,
        state=FSM.final_text,
    )
