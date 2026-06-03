from __future__ import annotations

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class User(Base):
    """用户表（占位）。

    - skills 约定：以 ucid 作为唯一标识
    - 后续可扩展：角色、绑定学生、审计维度等
    """

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    ucid: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    display_name: Mapped[str | None] = mapped_column(String(128), nullable=True)

