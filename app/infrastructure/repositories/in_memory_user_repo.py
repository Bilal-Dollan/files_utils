from app.ports.repositories import UserRepository, FileJobRepository
from app.domain.user.entities import User


class InMemoryUserRepository(UserRepository):
    def __init__(self, users: dict[str, User]):
        self._users = users

    def get_by_id(self, user_id: str) -> User:
        if user_id not in self._users:
            raise KeyError(f"User {user_id} not found")
        
        return self._users[user_id]