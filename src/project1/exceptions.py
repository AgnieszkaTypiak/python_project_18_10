class DownloadFileError(Exception):
    """Download file error"""
    pass

class NotFoundError(DownloadFileError):
    """File not found"""
    def __init__(self):
        super().__init__("File not found");
    pass

class AccessDeniedError(DownloadFileError):
    """Access denied"""
    def __init__(self):
        super().__init__("Access denided");
    pass       