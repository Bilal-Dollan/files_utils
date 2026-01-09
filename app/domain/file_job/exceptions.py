class FileJobError(Exception):
    pass


class TooManyFiles(FileJobError):
    pass


class FileTooLarge(FileJobError):
    pass