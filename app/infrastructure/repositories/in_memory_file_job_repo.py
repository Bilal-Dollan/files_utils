from app.domain.file_job.entities import FileJob
from app.ports.repositories import FileJobRepository


class InMemoryFileJobRepository(FileJobRepository):
    def __init__(self):
        self._jobs : dict[str, FileJob] = {}

    def save(self, job: FileJob) -> None:
        self._jobs[job.id] = job

    def get_all(self):
        return list[self._jobs.values]