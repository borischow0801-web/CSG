from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok
from app.domains.validation.schemas import ValidationStartIn

router = APIRouter()


@router.post("/start")
def start_validation(payload: ValidationStartIn):
    """启动校验编排（占位）。"""

    return ok({"todo": "start_validation", "received": payload.model_dump()})


@router.get("/runs/{run_id}")
def get_run(run_id: int):
    return ok({"todo": "get_run", "run_id": run_id})

