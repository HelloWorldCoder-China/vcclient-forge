from typing import Literal

from pydantic import BaseModel

DOWNLOAD_STATE = Literal["processing", "validating", "done", "error", "notice"]


class ModuleDownloadStatus(BaseModel):
    id: str
    status: DOWNLOAD_STATE
    progress: float
    error_message: str | None = None
