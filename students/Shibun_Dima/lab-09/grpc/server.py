import time
from concurrent import futures
from typing import Dict

import grpc

import request_service_pb2 as pb2
import request_service_pb2_grpc as pb2_grpc


# Простое in-memory "хранилище" привычек
class HabitStore:
    def __init__(self) -> None:
        # habit_id -> {daily_goal, total_water}
        self._data: Dict[int, Dict[str, int]] = {
            1: {"daily_goal": 2000, "total_water": 1200},
            2: {"daily_goal": 1500, "total_water": 800},
        }

    def get_metrics(self, habit_id: int) -> Dict[str, int] | None:
        return self._data.get(habit_id)

    def simulate_updates(self, habit_id: int):
        # Простая симуляция: каждые 2 секунды добавляем воду
        metrics = self._data.get(habit_id)
        if metrics is None:
            return
        for _ in range(5):
            metrics["total_water"] += 100
            yield metrics
            time.sleep(0.5)


store = HabitStore()


class HabitServiceServicer(pb2_grpc.HabitServiceServicer):
    def GetHabitMetrics(self, request: pb2.HabitId, context): # type: ignore
        habit_id = request.id
        metrics = store.get_metrics(habit_id)
        if metrics is None:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Habit not found")
            return pb2.HabitMetrics() # type: ignore
        return pb2.HabitMetrics( # type: ignore
            id=habit_id,
            daily_goal=metrics["daily_goal"],
            total_water=metrics["total_water"],
        )

    def StreamWaterUpdates(self, request: pb2.HabitId, context): # type: ignore
        habit_id = request.id
        metrics = store.get_metrics(habit_id)
        if metrics is None:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Habit not found")
            return
        for m in store.simulate_updates(habit_id):
            yield pb2.WaterUpdate( # type: ignore
                id=habit_id,
                total_water=m["total_water"],
            )


def serve(port: int = 50051) -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pb2_grpc.add_HabitServiceServicer_to_server(HabitServiceServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"[HabitService] gRPC server started on port {port}")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
