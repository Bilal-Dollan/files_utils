from app.ports.repositories import FileJobRepository, UserRepository
from app.application.file_job.commands import CreateFileJobCommand
from app.domain.file_job.exceptions import TooManyFiles
from app.domain.file_job.entities import FileJob
from app.application.file_job.dto import CreateFileJobResult
from app.domain.file_job.rules import UsagePolicy


class CreateFileJobHandler:
    MAX_FILES = 10

    def __init__(
            self,
            job_repo: FileJobRepository,
            user_repo: UserRepository,
            usage_policy: UsagePolicy,
    ):
        self.job_repo = job_repo
        self.user_repo = user_repo
        self.usage_policy = usage_policy

    def execute(self, command: CreateFileJobCommand) -> CreateFileJobResult:
        user = self.user_repo.get_by_id(command.user_id)
        user.ensure_active()

        self.usage_policy.validate(user=user, files=command.files)
        
        job = FileJob(
            user_id=command.user_id, 
            operation=command.operation,
            files=command.files,
            source=command.source,
        )

        self.job_repo.save(job)

        return CreateFileJobResult(
            job_id=job.id,
            status=job.status,
            accepted_files=len(job.files),
        )