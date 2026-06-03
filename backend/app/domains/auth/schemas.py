from __future__ import annotations

from pydantic import BaseModel


class OAuthCallbackIn(BaseModel):
    """SSO OAuth2 回调入参（占位）"""

    code: str
    state: str | None = None


class TokenOut(BaseModel):
    """登录态（占位）"""

    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    """用户信息（以 ucid 为唯一标识，占位）"""

    ucid: str
    display_name: str | None = None

