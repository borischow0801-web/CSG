from __future__ import annotations

from pydantic import BaseModel


class AuditLogOut(BaseModel):
    id: int
    action: str
    target_type: str
    target_id: str
    actor_ucid: str | None = None
    actor_role: str | None = None
    created_at_ts: int | None = None

