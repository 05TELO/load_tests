from pydantic import BaseModel, Field


class SeedAuthPlan(BaseModel):
    count: int = 0


class SeedsPlan(BaseModel):
    operations: SeedAuthPlan = Field(default_factory=SeedAuthPlan)
