from faststream.rabbit import RabbitQueue, RabbitExchange, ExchangeType
from app.bot.bot_depend import bot


class BrokerConfig:
    FIRST_NAME_EXCHANGE = "exchange_for_admin"

    FIRST_NAME_QUEUE = "queue_for_order_or_delete_table"
    FIRST_ROUTING_KEY = "send_message_about_order_or_delete_table"

    SECOND_QUEUE_FOR_SCHEDULER_LOGIC = "queue_for_scheduler"
    SECOND_ROUTING_SCHEDULER_KEY = "send_scheduler_logic"


class BrokerRoutingConfig:
    def __init__(self, rabit_settings: BrokerConfig):
        self.rabbit_settings = rabit_settings
        self.queue_order = RabbitQueue(
            name=rabit_settings.FIRST_NAME_QUEUE,
            routing_key=rabit_settings.FIRST_ROUTING_KEY,
        )
        self.queue_scheduler = RabbitQueue(
            name=rabit_settings.SECOND_QUEUE_FOR_SCHEDULER_LOGIC,
            routing_key=rabit_settings.SECOND_ROUTING_SCHEDULER_KEY,
        )
        self.exchange = RabbitExchange(
            name=rabit_settings.FIRST_NAME_EXCHANGE, type=ExchangeType.DIRECT
        )

    @staticmethod
    async def sheduler_handler(user_id: int, text: str) -> None:
        await bot.send_message(chat_id=user_id, text=text)


rabbit_settings = BrokerConfig()
rabbit = BrokerRoutingConfig(rabbit_settings)
