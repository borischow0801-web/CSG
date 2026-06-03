from __future__ import annotations

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from geoalchemy2 import Geometry

from app.database import Base


class District(Base):
    """学区（占位模型）。

    skills 要求：
    - PostGIS + GeoAlchemy2
    - polygon 字段存储学区面
    """

    __tablename__ = "districts"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(128), index=True)

    # SRID 4326（WGS84）为常见选择；具体以数据源为准
    polygon: Mapped[object] = mapped_column(Geometry(geometry_type="POLYGON", srid=4326))

