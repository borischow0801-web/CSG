from __future__ import annotations

from pydantic import BaseModel


class MaterialOut(BaseModel):
    id: int
    application_id: int
    filename: str
    object_key: str


class MaterialUploadInitIn(BaseModel):
    application_id: int
    filename: str
    content_type: str | None = None


class MaterialPreviewIn(BaseModel):
    watermark_viewer: str | None = None
    watermark_role: str | None = None
    watermark_time: str | None = None
    watermark_application_no: str | None = None

