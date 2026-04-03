import json
from event_bus.rabbitmq_config import get_channel, EXCHANGE_NAME  # type: ignore


class EventPublisher:
    def __init__(self) -> None:
        self.channel = get_channel()

    def publish(self, event_type: str, payload: dict) -> None:
        body = json.dumps({"type": event_type, "payload": payload})
        self.channel.basic_publish(
            exchange=EXCHANGE_NAME,
            routing_key="",
            body=body.encode("utf-8"),
        )
