from __future__ import annotations

from pydantic import BaseModel


class AdjustmentCreateIn(BaseModel):
    application_id: int
    reason: str | None = None

