import pytest

from app.domain.file_job.rules import UsagePolicy
from app.domain.file_job.value_objects import FileDescriptor
from app.domain.file_job.exceptions import TooManyFiles, FileTooLarge
from app.domain.user.entities import User, UserTier


def make_file(size_bytes: int, name: str = "file.pdf"):
    return FileDescriptor(
        file_id="f1",
        file_name=name,
        size_bytes=size_bytes,
        mime_type="application/pdf",
    )


def test_free_user_cannot_upload_more_than_limit():
    user = User(id="u1", is_active=True, tier=UserTier.FREE)
    files = [make_file(1024)] * 6  # 6 files (limit is 5)

    policy = UsagePolicy()

    with pytest.raises(TooManyFiles):
        policy.validate(user, files)


def test_free_user_cannot_upload_large_file():
    user = User(id="u1", is_active=True, tier=UserTier.FREE)
    files = [make_file(6 * 1024 * 1024)]  # 6 MB

    policy = UsagePolicy()

    with pytest.raises(FileTooLarge):
        policy.validate(user, files)


def test_paid_user_can_upload_more_and_larger_files():
    user = User(id="u2", is_active=True, tier=UserTier.PAID)
    files = [make_file(10 * 1024 * 1024)] * 10  # 10 files, 10 MB each

    policy = UsagePolicy()

    # should not raise
    policy.validate(user, files)
