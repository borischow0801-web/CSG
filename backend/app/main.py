from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.common.response import ok
from app.domains.audit.router import router as audit_router
from app.domains.auth.router import router as auth_router
from app.domains.applications.router import router as applications_router
from app.domains.gis.router import router as gis_router
from app.domains.materials.router import router as materials_router
from app.domains.review.router import router as review_router
from app.domains.sms.router import router as sms_router
from app.domains.validation.router import router as validation_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name)

    # 开发态 CORS（骨架阶段仅用于本地联调）
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health():
        return ok({"status": "up"})

    app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
    app.include_router(applications_router, prefix="/api/applications", tags=["applications"])
    app.include_router(validation_router, prefix="/api/validation", tags=["validation"])
    app.include_router(gis_router, prefix="/api/gis", tags=["gis"])
    app.include_router(materials_router, prefix="/api/materials", tags=["materials"])
    app.include_router(review_router, prefix="/api/review", tags=["review"])
    app.include_router(sms_router, prefix="/api/sms", tags=["sms"])
    app.include_router(audit_router, prefix="/api/audit", tags=["audit"])

    return app


app = create_app()

