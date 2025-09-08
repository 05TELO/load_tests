from httpx import Response
from locust.env import Environment

from clients.base_client import (
    BaseClient,
    get_http_client,
    get_locust_http_client,
)
from config import settings
from schema.users import (
    AuthResponse,
    SAuth,
)
from tools.routes import APIRoutes


class OperatorClient(BaseClient):
    def auth_api(self, credential: SAuth) -> Response:
        return self.post(APIRoutes.AUTH, json=credential.model_dump(mode="json"))

    def auth(self) -> AuthResponse:
        request = SAuth()
        response = self.auth_api(request)
        return AuthResponse.model_validate_json(response.text)


def get_operator_client() -> OperatorClient:
    return OperatorClient(client=get_http_client(settings.http_client))


def get_operator_locust_client(environment: Environment) -> OperatorClient:
    return OperatorClient(
        client=get_locust_http_client(settings.http_client, environment)
    )
