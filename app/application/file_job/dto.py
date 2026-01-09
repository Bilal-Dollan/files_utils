from dataclasses import dataclass
from app.domain.file_job.entities import JobStatus

@dataclass
class CreateFileJobResult:
    job_id: str
    status: JobStatus
    accepted_files: int