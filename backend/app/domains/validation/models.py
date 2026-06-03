from __future__ import annotations

import enum

from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ValidationStatus(str, enum.Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class ValidationRun(Base):
    """一次校验编排（占位模型）。

    skills 要求：
    - 定义 ValidationRun / ValidationStep
    - 记录每一步请求摘要、回执引用、耗时
    """

    __tablename__ = "validation_runs"

    id: Mapped[int] = mapped_column(primary_key=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), index=True)

    status: Mapped[ValidationStatus] = mapped_column(String(16), default=ValidationStatus.PENDING, index=True)

    steps: Mapped[list["ValidationStep"]] = relationship(
        "ValidationStep",
        back_populates="run",
        cascade="all, delete-orphan",
    )


class ValidationStep(Base):
    """校验步骤（占位模型）。"""

    __tablename__ = "validation_steps"

    id: Mapped[int] = mapped_column(primary_key=True)
    run_id: Mapped[int] = mapped_column(ForeignKey("validation_runs.id"), index=True)

    # skills：使用 action_code（字符串）注册校验步骤
    action_code: Mapped[str] = mapped_column(String(64), index=True)

    status: Mapped[ValidationStatus] = mapped_column(String(16), default=ValidationStatus.PENDING, index=True)

    # 记录请求摘要、回执引用（例如外部系统回执号/文件引用）
    request_digest: Mapped[str | None] = mapped_column(Text, nullable=True)
    receipt_ref: Mapped[str | None] = mapped_column(String(128), nullable=True)
    duration_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)

    run: Mapped["ValidationRun"] = relationship("ValidationRun", back_populates="steps")

