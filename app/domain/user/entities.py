from dataclasses import dataclass, field
from uuid import uuid4
from enum import Enum


class UserTier(Enum):
    FREE = "free"
    PAID = "paid"


@dataclass
class User:
    id: str
    is_active: bool
    tier: UserTier = UserTier.FREE

    def ensure_active(self):
        if not self.is_active:
            raise PermissionError("User is inactive")
        