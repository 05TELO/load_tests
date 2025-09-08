import random

from pydantic import BaseModel, Field


class SeedAuthResult(BaseModel):
    user_id: int


class SeedsResult(BaseModel):
    users: list[SeedAuthResult] = Field(default_factory=list)

    def get_next_operation(self) -> SeedAuthResult:
        return self.users.pop(0)

    def get_random_operation(self) -> SeedAuthResult:
        return random.choice(self.users)  # noqa: S311
