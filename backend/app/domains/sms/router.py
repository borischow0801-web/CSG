from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok
from app.domains.sms.schemas import SmsSendIn

router = APIRouter()


@router.post("/send")
def send_sms(payload: SmsSendIn):
    """短信发送（占位）。真实实现应调用 integrations/sms/adapter 并记录日志。"""

    return ok({"todo": "send_sms", "received": payload.model_dump()})

