from __future__ import annotations

from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class SmsLog(Base):
    """短信发送日志（占位）。"""

    __tablename__ = "sms_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    phone: Mapped[str] = mapped_column(String(32), index=True)
    template_code: Mapped[str] = mapped_column(String(64), index=True)
    variables_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    provider_message_id: Mapped[str | None] = mapped_column(String(128), nullable=True)
    status: Mapped[str] = mapped_column(String(16), default="PENDING", index=True)
    created_at_ts: Mapped[int | None] = mapped_column(Integer, nullable=True)

