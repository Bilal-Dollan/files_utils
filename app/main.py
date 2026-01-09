from app.bootstrap import build_create_file_job_handler
from app.application.file_job.commands import CreateFileJobCommand
from app.domain.file_job.value_objects import FileDescriptor, FileOperation


def main():
    handler = build_create_file_job_handler()

    command = CreateFileJobCommand(
        user_id="user_1",
        files=[
            FileDescriptor(
                file_id="file_123",
                file_name="example.pdf",
                size_bytes=1024 * 1024,  # 1 MB
                mime_type="application/pdf",
            )
        ],
        operation=FileOperation.PDF_TO_IMAGE,
        source="manual_test",
    )

    result = handler.execute(command)

    print("Job created successfully")
    print(f"Job ID: {result.job_id}")
    print(f"Status: {result.status.value}")
    print(f"Accepted files: {result.accepted_files}")


if __name__ == "__main__":
    main()
