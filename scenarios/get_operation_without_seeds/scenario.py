from locust import task

from schema.users import AuthResponse
from tools.locust.task_set import BaseLocustSequentialTaskSet
from tools.locust.user import BaseLocustUser


class GetAuthSequentialTaskSet(BaseLocustSequentialTaskSet):
    users: AuthResponse | None = None

    @task
    def auth(self):
        self.users = self.operator_client.auth()


class GetAuthUser(BaseLocustUser):
    tasks = (GetAuthSequentialTaskSet,)
