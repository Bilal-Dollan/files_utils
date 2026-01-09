from abc import ABC, abstractmethod
from app.domain.file_job.entities import FileJob
from app.domain.user.entities import User 

class FileJobRepository(ABC):
    @abstractmethod
    def save(seld, job: FileJob) -> None:
        pass


class UserRepository(ABC):
    @abstractmethod
    def get_by_id(self, user_id: str) -> User:
        pass