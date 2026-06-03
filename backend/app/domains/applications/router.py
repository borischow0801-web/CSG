from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok
from app.domains.applications.schemas import ApplicationCreateIn

router = APIRouter()


@router.get("/")
def list_applications():
    return ok([])


@router.post("/")
def create_application(payload: ApplicationCreateIn):
    return ok({"todo": "create_application", "received": payload.model_dump()})


@router.post("/{application_id}/submit")
def submit_application(application_id: int):
    """提交申请单（占位）。提交后应进入 SUBMITTED/VALIDATING 流程并写审计。"""

    return ok({"todo": "submit_application", "application_id": application_id})

