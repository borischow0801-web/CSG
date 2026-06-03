from __future__ import annotations

from typing import Any

from fastapi.responses import JSONResponse


def ok(data: Any = None, message: str = "ok", code: int = 0) -> JSONResponse:
    """统一响应结构：{ code, message, data }"""

    return JSONResponse({"code": code, "message": message, "data": data})


def error(message: str, code: int = 1, data: Any = None, status_code: int = 400) -> JSONResponse:
    """统一错误响应结构：{ code, message, data }"""

    return JSONResponse(
        {"code": code, "message": message, "data": data},
        status_code=status_code,
    )

