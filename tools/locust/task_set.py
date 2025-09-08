from locust import SequentialTaskSet, TaskSet

from clients.operator_client import OperatorClient, get_operator_locust_client


class BaseLocustTaskSet(TaskSet):
    operator_client: OperatorClient

    def on_start(self) -> None:
        self.operator_client = get_operator_locust_client(self.user.environment)


class BaseLocustSequentialTaskSet(SequentialTaskSet):
    operator_client: OperatorClient

    def on_start(self) -> None:
        self.operator_client = get_operator_locust_client(self.user.environment)
