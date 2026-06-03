from __future__ import annotations

from fastapi import APIRouter

from app.common.response import ok
from app.domains.materials.schemas import MaterialPreviewIn, MaterialUploadInitIn

router = APIRouter()


@router.post("/upload/init")
def upload_init(payload: MaterialUploadInitIn):
    """初始化上传（占位）。

    实际实现可返回：预签名 URL / 分片信息 / object_key 等。
    """

    return ok({"todo": "upload_init", "received": payload.model_dump()})


@router.get("/{material_id}/download")
def download(material_id: int):
    """下载材料（占位）。下载前应记录访问日志。"""

    return ok({"todo": "download", "material_id": material_id})


@router.post("/{material_id}/preview")
def preview(material_id: int, payload: MaterialPreviewIn):
    """在线预览（占位）。

    skills：预留动态水印参数（查看人/时间/申请单号）
    """

    return ok({"todo": "preview", "material_id": material_id, "watermark": payload.model_dump()})

