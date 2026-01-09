from dataclasses import dataclass
from app.domain.file_job.value_objects import FileDescriptor, FileOperation


@dataclass
class CreateFileJobCommand:
    user_id: str
    files: list[FileDescriptor]
    operation: FileOperation
    source: str
