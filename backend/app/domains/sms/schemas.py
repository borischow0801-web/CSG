from __future__ import annotations

from pydantic import BaseModel


class SmsSendIn(BaseModel):
    phone: str
    template_code: str
    variables: dict[str, object] = {}

