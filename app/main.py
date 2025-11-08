from contextlib import asynccontextmanager
from aiogram.types import Update
from fastapi import Request
from app.bot.main_bot import start_bot
from app.bot.bot_depend import bot, dp
from fastapi import FastAPI, APIRouter
import logging
import uvicorn
from app.config import broker, scheduler, settings
from app.api.router import rabbitmq_subscriber_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.info(f"Bot is starting")
    await start_bot()
    await broker.start()
    scheduler.start()
    name_webhook = settings.get_webhook_url
    await bot.set_webhook(url=name_webhook, drop_pending_updates=True)
    logging.info(f"Webhook started for {name_webhook}")
    yield
    logging.error("Webhook stopped")
    logging.error(f"Bot was stopped")
    await broker.close()
    scheduler.shutdown()


my_app = FastAPI(lifespan=lifespan)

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


my_app.include_router(router)
my_app.include_router(rabbitmq_subscriber_router)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    uvicorn.run(
        "main:my_app", host=settings.APP_HOST, port=settings.APP_PORT, reload=True
    )
