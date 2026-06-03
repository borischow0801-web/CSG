你是一个政务系统后端架构师。

请基于以下技术栈生成后端项目骨架：
- FastAPI
- SQLAlchemy 2.0
- PostgreSQL
- Celery + Redis
- Pydantic v2

要求：
1. 使用 app/ 作为根目录
2. 按 domain 划分模块（auth, applications, validation, gis, materials, review, audit）
3. 提供 main.py、config.py、database.py、celery_app.py
4. 每个模块至少包含 router.py / models.py / schemas.py
5. 所有路由只返回占位响应，不实现具体业务逻辑
6. 项目可通过 `uvicorn app.main:app` 正常启动
