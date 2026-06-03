from __future__ import annotations

from pydantic import BaseModel


class DistrictOut(BaseModel):
    id: int
    name: str


class DistrictMatchIn(BaseModel):
    lon: float
    lat: float

