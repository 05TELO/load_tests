from enum import Enum


class APIRoutes(str, Enum):
    AUTH = "/users/token"

    def __str__(self):
        return self.value
