# Backend（FastAPI 空壳工程）

## 启动

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 约定
- `app/` 为后端根包
- 按 domain 划分模块：`auth, applications, validation, gis, materials, review, audit`
- 路由统一返回 `{ code, message, data }` 占位结构

