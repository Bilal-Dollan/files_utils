from dataclasses import dataclass
from enum import Enum


class FileOperation(Enum):
    PDF_TO_IMAGE = "pdf_to_image"
    IMAGE_TO_PDF = "image_to_pdf"
    MERGE_PDF = "merge_pdf"
    EXTRACT_PAGES = "extract_pages"


@dataclass(frozen=True)
class FileDescriptor:
    file_id: str
    file_name: str
    size_bytes: int
    mime_type: str