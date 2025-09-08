from locust import events, task
from locust.env import Environment

from seeds.builder import get_seeds_builder
from seeds.dumps import save_seeds_result
from seeds.schema.plan import SeedAuthPlan, SeedsPlan
from seeds.schema.result import SeedAuthResult
from tools.locust.task_set import BaseLocustTaskSet
from tools.locust.user import BaseLocustUser


@events.init.add_listener
def init(environment: Environment, **kwargs):
    builder = get_seeds_builder()
    result = builder.build(plan=SeedsPlan(operations=SeedAuthPlan(count=20)))
    save_seeds_result(result=result, scenario="get_operations_with_seeds")

    environment.seeds = result


class GetAuthTaskSet(BaseLocustTaskSet):
    seed_auth: SeedAuthResult

    def on_start(self) -> None:
        super().on_start()

        self.seed_operation = self.user.environment.seeds.get_random_user()

    @task(1)
    def auth(self):
        self.operator_client.auth()


class GetOperationUser(BaseLocustUser):
    tasks = (GetAuthTaskSet,)
