from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr


class SUser(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    email: str
    created_at: datetime


class AuthResponse(BaseModel):
    access: str
    refresh: str
    user: SUser


class SAuth(BaseModel):
    email: EmailStr = "admin@gmail.com"
    password: str = "dNQEbyuliqnAwNaYr9ik"  # noqa: S105
