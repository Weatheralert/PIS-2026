import json
import threading
import time
import pika
from event_bus.rabbitmq_config import get_connection, EXCHANGE_NAME # type: ignore


def callback(ch, method, properties, body: bytes):
    message = json.loads(body.decode("utf-8"))
    event_type = message.get("type")
    payload = message.get("payload", {})

    if event_type == "DailyGoalReached":
        print(
            f"[Notification] Daily water goal reached for habit {payload.get('habit_id')}, "
            f"goal={payload.get('daily_goal')}, total={payload.get('total')}"
        )
    elif event_type == "SleepQualityCalculated":
        print(
            f"[Notification] Sleep quality calculated for sleep {payload.get('sleep_id')}, "
            f"quality={payload.get('quality')}"
        )
    else:
        print(f"[Notification] Unknown event: {event_type}")


def start_consumer():
    connection = get_connection()
    channel = connection.channel()
    channel.exchange_declare(exchange=EXCHANGE_NAME, exchange_type="fanout", durable=True)
    result = channel.queue_declare(queue="", exclusive=True)
    queue_name = result.method.queue
    channel.queue_bind(exchange=EXCHANGE_NAME, queue=queue_name)

    channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
    print("[Notification] Waiting for events...")
    channel.start_consuming()


if __name__ == "__main__":
    # simple blocking run
    start_consumer()
