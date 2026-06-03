from __future__ import annotations

import enum

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ApplicationStatus(str, enum.Enum):
    """申请单状态枚举（skills 约定）。"""

    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    VALIDATING = "VALIDATING"
    NEED_MATERIAL = "NEED_MATERIAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    ARCHIVED = "ARCHIVED"


class Application(Base):
    """申请单（占位模型）。

    skills 要求：
    - 年度维度 year
    - 支持多草稿，但提交时校验唯一（业务逻辑后续补）
    - previous_application_id：驳回再提交链
    - 状态迁移需遵循 conventions/status-machine.md（后续在 service 层实现并写审计）
    """

    __tablename__ = "applications"

    id: Mapped[int] = mapped_column(primary_key=True)
    year: Mapped[int] = mapped_column(Integer, index=True)

    # 申请人/学生信息在骨架阶段不展开；后续可做身份证加密存储 & 前端脱敏展示（conventions/security-privacy.md）
    applicant_name: Mapped[str | None] = mapped_column(String(64), nullable=True)

    status: Mapped[ApplicationStatus] = mapped_column(String(32), default=ApplicationStatus.DRAFT, index=True)

    previous_application_id: Mapped[int | None] = mapped_column(
        ForeignKey("applications.id"),
        nullable=True,
        index=True,
    )
    previous_application: Mapped["Application | None"] = relationship(
        "Application", remote_side="Application.id"
    )

