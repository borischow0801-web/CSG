from __future__ import annotations

from pydantic import BaseModel

from app.domains.validation.models import ValidationStatus


class ValidationRunOut(BaseModel):
    id: int
    application_id: int
    status: ValidationStatus


class ValidationStartIn(BaseModel):
    application_id: int

