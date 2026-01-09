from app.domain.user.entities import User, UserTier
from app.domain.file_job.exceptions import TooManyFiles, FileTooLarge
from app.domain.file_job.value_objects import FileDescriptor


class UsagePolicy:
    FREE_MAX_FILES = 5
    FREE_MAX_FILE_SIZE = 5 * 1024 * 1024      # 5 MB

    PAID_MAX_FILES = 10
    PAID_MAX_FILE_SIZE = 20 * 1024 * 1024     # 20 MB

    def validate(self, user: User, files: list[FileDescriptor]) -> None:
        if user.tier == UserTier.FREE:
            self._validate_free(files)
        else:
            self._validate_paid(files)

    def _validate_free(self, files: list[FileDescriptor]) -> None:
        if len(files) > self.FREE_MAX_FILES:
            raise TooManyFiles("Free tier file limit exceeded")

        for f in files:
            if f.size_bytes > self.FREE_MAX_FILE_SIZE:
                raise FileTooLarge(f"{f.file_name} exceeds free tier limit")

    def _validate_paid(self, files: list[FileDescriptor]) -> None:
        if len(files) > self.PAID_MAX_FILES:
            raise TooManyFiles("Paid tier file limit exceeded")

        for f in files:
            if f.size_bytes > self.PAID_MAX_FILE_SIZE:
                raise FileTooLarge(f"{f.file_name} exceeds paid tier limit")