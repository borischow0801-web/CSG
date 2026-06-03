from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok
from app.domains.auth.schemas import OAuthCallbackIn

router = APIRouter()


@router.get("/sso/authorize")
def sso_authorize():
    """OAuth2 授权入口（占位）。

    skills 约定流程：code → token → userinfo
    实际实现时应跳转到 settings.sso_auth_url 并携带 client_id/state/redirect_uri 等参数。
    """

    return ok({"next": "redirect_to_sso_authorize_url"})


@router.post("/sso/callback")
def sso_callback(payload: OAuthCallbackIn):
    """OAuth2 回调处理（占位）。"""

    return ok({"received": payload.model_dump()})


@router.post("/bind-student")
def bind_student():
    """用户与学生绑定（占位）。"""

    return ok({"status": "bind_student_todo"})


@router.post("/unbind-student")
def unbind_student():
    """用户与学生解绑（占位，解绑应写审计日志）。"""

    return ok({"status": "unbind_student_todo"})

