from enum import Enum
from dataclasses import dataclass, field
from .value_objects import FileDescriptor, FileOperation
from uuid import uuid4
from datetime import datetime


class JobStatus(Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class FileJob:
    user_id: str
    operation: FileOperation
    files: list[FileDescriptor]
    source: str
    status: JobStatus = JobStatus.PENDING
    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now())

    def start(self):
        if self.status != JobStatus.PENDING:
            raise ValueError("Job cannot be started")
        self.status = JobStatus.PROCESSING
