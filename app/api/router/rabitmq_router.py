from datetime import datetime, timedelta
import logging
from aiogram.exceptions import TelegramBadRequest
from faststream.rabbit.fastapi import RabbitRouter, RabbitMessage
from app.bot.bot_depend import bot
from .broker_config import rabbit
from app.config import settings, scheduler

router = RabbitRouter()


@router.subscriber(queue=rabbit.queue_order, exchange=rabbit.exchange)
async def send_admin_message_about_order_table(msg: RabbitMessage) -> None:
    for admin_id in settings.ADMIN_ID:
        try:
            logging.info(f"Sending message: {msg.body} for admin: {admin_id}")
            await bot.send_message(chat_id=admin_id, text=msg.body)
        except TelegramBadRequest as e:
            logging.error(
                "Ошибка возникла скорее всего из за того что айди админа не был найден, проверьте ADMIN_ID",
                e,
            )
            raise e


@router.subscriber(queue=rabbit.queue_scheduler, exchange=rabbit.exchange)
async def get_scheduler_message(user_id: int) -> None:
    date = datetime.now()
    scheduler_message = [
        {"data": date + timedelta(hours=1), "text": "Спасибо за то что выбрали нас"},
        {
            "data": date + timedelta(days=3),
            "text": "Не хотите снова забронировать у нас столик?",
        },
    ]
    for num, item in enumerate(scheduler_message):

        uniq_id = f"user_{user_id}_{num}"
        scheduler.add_job(
            rabbit.sheduler_handler,
            trigger="date",
            run_date=item["data"],
            args=[user_id, item["text"]],
            id=uniq_id,
            replace_existing=True,
        )
        logging.info(f"Scheduler message was planned to id_client: {user_id}")
