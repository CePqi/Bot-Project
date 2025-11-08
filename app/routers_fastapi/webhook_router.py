from aiogram.types import Update
from fastapi import Request
from app.bot.bot_depend import bot, dp
from fastapi import APIRouter
import logging

router = APIRouter()


@router.post("/webhook")
async def get_updates_telegram(request: Request):
    try:
        update_data = await request.json()
        update = Update.model_validate(update_data)
        await dp.feed_update(bot, update)
        logging.info(f"Received update: {update}")
    except Exception as err:
        logging.error("Обновление успешно обработано")
        raise err
