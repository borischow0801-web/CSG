from __future__ import annotations

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class ReviewAdjustment(Base):
    """人工复核/调整记录（占位）。

    skills（07-review-adjustment）会补充更细的调整模型；骨架阶段先留表占位。
    """

    __tablename__ = "review_adjustments"

    id: Mapped[int] = mapped_column(primary_key=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), index=True)
    reviewer_ucid: Mapped[str | None] = mapped_column(String(64), nullable=True)
    reason: Mapped[str | None] = mapped_column(Text, nullable=True)

