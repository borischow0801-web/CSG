from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok
from app.domains.review.schemas import AdjustmentCreateIn

router = APIRouter()


@router.post("/adjust")
def adjust(payload: AdjustmentCreateIn):
    """人工调整（占位）。实际实现应：校验权限、写审计、更新申请单状态/学区等。"""

    return ok({"todo": "adjust", "received": payload.model_dump()})

