from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok

router = APIRouter()


@router.get("/logs")
def list_logs():
    """审计日志查询（只读，占位）。"""

    return ok([])

