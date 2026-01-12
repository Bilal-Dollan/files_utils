from telegram import Update
from telegram.ext import ContextTypes

from app.application.file_job.commands import CreateFileJobCommand
from app.domain.file_job.value_objects import FileOperation
from app.adapters.telegram.mapper import telegram_document_to_file_descriptor
from app.bootstrap import build_create_file_job_handler
from app.domain.file_job.exceptions import (
    TooManyFiles,
    FileTooLarge,
)
from app.domain.user.exceptions import UserInactive


# Build handler once (later we’ll improve this)
create_file_job_handler = build_create_file_job_handler()


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.document:
        return

    user_id = str(update.message.from_user.id)

    file_descriptor = telegram_document_to_file_descriptor(
        update.message.document
    )

    command = CreateFileJobCommand(
        user_id=user_id,
        files=[file_descriptor],
        operation=FileOperation.PDF_TO_IMAGE,
        source="telegram",
    )

    try:
        result = create_file_job_handler.execute(command)

        await update.message.reply_text(
            f"✅ Job created\n"
            f"Job ID: {result.job_id}\n"
            f"Status: {result.status.value}"
        )

    except TooManyFiles:
        await update.message.reply_text("❌ Too many files for your plan.")

    except FileTooLarge:
        await update.message.reply_text("❌ File is too large.")

    except UserInactive:
        await update.message.reply_text("❌ Your account is inactive.")

    except Exception:
        await update.message.reply_text("❌ Something went wrong.")
