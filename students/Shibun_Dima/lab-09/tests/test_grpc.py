import threading
import time

import grpc

import request_service_pb2 as pb2 # type: ignore
import request_service_pb2_grpc as pb2_grpc # type: ignore
from grpc import RpcError

from server import serve # type: ignore


def run_server_in_thread():
    t = threading.Thread(target=serve, kwargs={"port": 50052}, daemon=True)
    t.start()
    time.sleep(0.5)  # даём серверу подняться
    return t


def test_get_habit_metrics():
    run_server_in_thread()
    with grpc.insecure_channel("localhost:50052") as channel:
        stub = pb2_grpc.HabitServiceStub(channel)
        response = stub.GetHabitMetrics(pb2.HabitId(id=1))
        assert response.id == 1
        assert response.daily_goal > 0


def test_get_habit_metrics_not_found():
    run_server_in_thread()
    with grpc.insecure_channel("localhost:50052") as channel:
        stub = pb2_grpc.HabitServiceStub(channel)
        try:
            stub.GetHabitMetrics(pb2.HabitId(id=999))
            assert False, "Expected NOT_FOUND"
        except RpcError as e:
            assert e.code() == grpc.StatusCode.NOT_FOUND


def test_stream_water_updates():
    run_server_in_thread()
    with grpc.insecure_channel("localhost:50052") as channel:
        stub = pb2_grpc.HabitServiceStub(channel)
        updates = stub.StreamWaterUpdates(pb2.HabitId(id=1))
        count = 0
        for update in updates:
            assert update.id == 1
            count += 1
            if count >= 3:
                break
        assert count >= 3
