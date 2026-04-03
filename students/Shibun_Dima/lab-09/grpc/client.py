import grpc

import request_service_pb2 as pb2
import request_service_pb2_grpc as pb2_grpc


def get_habit_metrics(habit_id: int, host: str = "localhost", port: int = 50051):
    with grpc.insecure_channel(f"{host}:{port}") as channel:
        stub = pb2_grpc.HabitServiceStub(channel)
        response = stub.GetHabitMetrics(pb2.HabitId(id=habit_id))
        print(
            f"[SleepService] Habit {response.id}: "
            f"daily_goal={response.daily_goal}, total_water={response.total_water}"
        )
        return response


def stream_water_updates(habit_id: int, host: str = "localhost", port: int = 50051):
    with grpc.insecure_channel(f"{host}:{port}") as channel:
        stub = pb2_grpc.HabitServiceStub(channel)
        updates = stub.StreamWaterUpdates(pb2.HabitId(id=habit_id))
        print(f"[SleepService] Subscribed to water updates for habit {habit_id}")
        for update in updates:
            print(
                f"[SleepService] Update: habit={update.id}, total_water={update.total_water}"
            )


if __name__ == "__main__":
    # Пример использования: сначала запрос метрик, потом стрим
    get_habit_metrics(1)
    stream_water_updates(1)
