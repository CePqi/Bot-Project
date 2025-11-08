from contextlib import asynccontextmanager
from app.bot.main_bot import start_bot
from app.bot.bot_depend import bot
from fastapi import FastAPI
import logging
import uvicorn
from app.config import broker, scheduler, settings
from app.api.router import rabbitmq_subscriber_router
from app.routers_fastapi import webhook_router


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


def register_routers(app: FastAPI):
    app.include_router(rabbitmq_subscriber_router)
    app.include_router(webhook_router)


app = FastAPI(lifespan=lifespan)
register_routers(app)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    uvicorn.run("main:app", host=settings.APP_HOST, port=settings.APP_PORT, reload=True)
