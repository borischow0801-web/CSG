from __future__ import annotations

from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Material(Base):
    """材料元数据（占位）。

    skills 要求：
    - 使用 MinIO 作为对象存储（实现放在 integrations/minio，骨架阶段不接入）
    - 支持上传/下载/预览（路由先占位）
    - 预留动态水印参数（查看人/时间/申请单号）
    """

    __tablename__ = "materials"

    id: Mapped[int] = mapped_column(primary_key=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), index=True)
    filename: Mapped[str] = mapped_column(String(256))
    content_type: Mapped[str | None] = mapped_column(String(64), nullable=True)
    object_key: Mapped[str] = mapped_column(String(512), unique=True, index=True)


class MaterialAccessLog(Base):
    """材料访问日志（conventions/security-privacy.md 要求留痕）。"""

    __tablename__ = "material_access_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    material_id: Mapped[int] = mapped_column(ForeignKey("materials.id"), index=True)

    viewer_ucid: Mapped[str | None] = mapped_column(String(64), nullable=True)
    viewer_role: Mapped[str | None] = mapped_column(String(64), nullable=True)

    action: Mapped[str] = mapped_column(String(32))  # view/download/preview
    watermark_params: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at_ts: Mapped[int | None] = mapped_column(Integer, nullable=True)  # epoch seconds，占位

