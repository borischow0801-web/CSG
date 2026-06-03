from __future__ import annotations

from pydantic import BaseModel

from app.domains.applications.models import ApplicationStatus


class ApplicationOut(BaseModel):
    id: int
    year: int
    status: ApplicationStatus


class ApplicationCreateIn(BaseModel):
    year: int

