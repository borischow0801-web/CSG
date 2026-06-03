from __future__ import annotations

from sqlalchemy.orm import Session

# 说明：骨架阶段不引入具体 GIS 逻辑实现，仅提供接口形态。
# 真正实现时应使用 PostGIS 函数（ST_Contains / ST_Within）进行点面命中。


def match_district_by_lon_lat(*, db: Session, lon: float, lat: float):
    """输入经纬度，返回命中的学区（占位）。

    skills 要求：提供函数：输入经纬度，返回命中的学区
    """

    _ = (db, lon, lat)
    return None

