from app.domain.user.entities import User, UserTier
from app.domain.file_job.entities import FileJob
from app.ports.repositories import UserRepository, FileJobRepository
from app.application.file_job.commands import CreateFileJobCommand
from app.application.file_job.handlers import CreateFileJobHandler
from app.domain.file_job.rules import UsagePolicy
from app.domain.file_job.value_objects import FileDescriptor, FileOperation
from app.domain.user.entities import User, UserTier


class FakeUserRepository(UserRepository):
    def __init__(self, users: dict):
        self.users = users

    def get_by_id(self, user_id: str) -> User:
        return self.users[user_id]


class FakeFileJobRepository(FileJobRepository):
    def __init__(self):
        self.saved_jobs: list[FileJob] = []

    def save(self, job: FileJob) -> None:
        self.saved_jobs.append(job)


def make_file(size_bytes: int):
    return FileDescriptor(
        file_id="f1",
        file_name="file.pdf",
        size_bytes=size_bytes,
        mime_type="application/pdf",
    )


def test_create_file_job_successfully():
    user = User(id="u1", is_active=True, tier=UserTier.FREE)

    user_repo = FakeUserRepository({"u1": user})
    job_repo = FakeFileJobRepository()
    policy = UsagePolicy()

    handler = CreateFileJobHandler(
        job_repo=job_repo,
        user_repo=user_repo,
        usage_policy=policy,
    )

    command = CreateFileJobCommand(
        user_id="u1",
        files=[make_file(1024)],
        operation=FileOperation.PDF_TO_IMAGE,
        source="telegram",
    )

    result = handler.execute(command)

    assert result.status.value == "pending"
    assert result.accepted_files == 1
    assert len(job_repo.saved_jobs) == 1
