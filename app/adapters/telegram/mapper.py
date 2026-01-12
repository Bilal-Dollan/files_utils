from app.domain.file_job.value_objects import FileDescriptor


def telegram_document_to_file_descriptor(document) -> FileDescriptor:
    return FileDescriptor(
        file_id=document.file_id,
        file_name=document.file_name or "unknown",
        size_bytes=document.file_size,
        mime_type=document.mime_type or "application/octet-stream",
    )