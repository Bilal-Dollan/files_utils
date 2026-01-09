from app.application.file_job.handlers import CreateFileJobHandler
from app.domain.file_job.rules import UsagePolicy
from app.domain.user.entities import User, UserTier
from app.infrastructure.repositories.in_memory_user_repo import InMemoryUserRepository
from app.infrastructure.repositories.in_memory_file_job_repo import InMemoryFileJobRepository


def build_create_file_job_handler() -> CreateFileJobHandler:
    users = {
        "user_1": User(
            id="user_1",
            is_active=True,
            tier=UserTier.FREE,
        )
    }
    user_repo = InMemoryUserRepository(users)
    job_repo = InMemoryFileJobRepository()
    usage_policy = UsagePolicy()

    return CreateFileJobHandler(
        user_repo=user_repo,
        job_repo=job_repo,
        usage_policy=usage_policy,
    )

