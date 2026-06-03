from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.response import ok
from app.database import get_db
from app.domains.gis.schemas import DistrictMatchIn
from app.domains.gis.service import match_district_by_lon_lat

router = APIRouter()


@router.post("/districts/match")
def match_district(payload: DistrictMatchIn, db: Session = Depends(get_db)):
    district = match_district_by_lon_lat(db=db, lon=payload.lon, lat=payload.lat)
    return ok({"matched": district})

