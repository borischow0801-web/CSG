# 初升高家庭区域审核系统  
## 前后端一体化技术栈说明（Tech Stack）

> 本系统面向政务场景，服务对象包括学生/家长申报端与区、市招办审批端。  
> 设计目标：**稳定、可审计、可追溯、可独立开发、可逐步演进**。

---

## 一、总体技术架构概览

### 架构形态
- **模块化单体（Modular Monolith）**
- 前后端分离
- 后端异步任务 + GIS 空间计算
- 支持后期平滑拆分微服务

### 关键设计原则
- 以「申请单」为核心业务对象（年度维度，一人一单）
- 自动校验可直接终态通过，但允许人工事后调整（留痕）
- 外部接口不稳定 → 异步 + 重试 + 人工兜底
- 强审计、强证据链、强解释性

---

## 二、后端技术栈（Python 主线）

### 1. Web 与业务层
| 领域 | 技术 |
|---|---|
| Web 框架 | FastAPI |
| API 风格 | RESTful + OpenAPI |
| 数据校验 | Pydantic v2 |
| 配置管理 | pydantic-settings |
| 依赖注入 | FastAPI Depends |

---

### 2. 数据与持久化
| 领域 | 技术 |
|---|---|
| ORM | SQLAlchemy 2.0 |
| 数据库 | PostgreSQL |
| 空间扩展 | PostGIS |
| 数据迁移 | Alembic |
| 加密 | Fernet / 国密实现（可选） |

---

### 3. 异步与任务编排
| 领域 | 技术 |
|---|---|
| 任务队列 | Celery |
| Broker | Redis |
| 重试机制 | tenacity |
| 超时策略 | 单接口 10s，最多 3 次 |
| 场景 | 户籍/房产校验、GIS 解析、短信发送 |

---

### 4. 外部系统集成
| 系统 | 技术 |
|---|---|
| 户籍/房产接口 | HTTP(S) API（JSON / XML） |
| HTTP 客户端 | httpx |
| XML 解析 | lxml / xmltodict |
| 统一身份认证 | OAuth2（code → token → userinfo） |
| 短信平台 | HTTP API |

---

### 5. GIS 与空间计算
| 领域 | 技术 |
|---|---|
| 空间计算 | PostGIS |
| ORM 支持 | GeoAlchemy2 |
| 点面计算 | ST_Contains / ST_Within |
| 地理编码 | 高德地图 API（备选天地图） |
| 学区维护 | Polygon（后台地图组件） |

---

### 6. 文件与材料管理
| 领域 | 技术 |
|---|---|
| 对象存储 | MinIO（S3 兼容） |
| 文件类型 | PDF / JPG / PNG |
| 在线预览 | 后端流式返回 |
| 动态水印 | 后端生成（查看人/时间/单位） |
| 防篡改 | Hash + 审计日志 |

---

### 7. 权限、安全与审计
| 领域 | 技术 |
|---|---|
| 认证 | JWT + SSO |
| 授权 | Casbin（RBAC） |
| 角色 | 家长 / 区招办 / 市招办 / 审计 |
| 审计日志 | audit_log 表 |
| 隐私保护 | 身份证加密 + 前端脱敏 |

---

## 三、前端技术栈（统一仓库，两套形态）

### 1. 前端总体策略
- **一个前端代码仓库**
- **两套 UI 形态**
  - 申报端：移动优先（H5），兼容 PC
  - 审批端：PC 优先（管理台）
- 共享：API、状态管理、鉴权、表单校验、上传逻辑

---

### 2. 前端基础技术选型（统一）

| 领域 | 技术 |
|---|---|
| 语言 | TypeScript |
| 框架 | React 18 |
| 构建工具 | Vite |
| 路由 | React Router v6 |
| 状态管理 | Zustand |
| HTTP | Axios |
| 表单 | React Hook Form |
| 校验 | Zod |
| 工具库 | Dayjs / Lodash |

---

### 3. 申报端（学生 / 家长）

| 领域 | 技术 |
|---|---|
| UI 组件 | Ant Design Mobile |
| 终端 | 手机优先，PC 自适应 |
| 表单形态 | 多步表单（Steps） |
| 文件上传 | Upload 组件 |
| 能力 | 草稿保存、材料上传、进度查看 |

---

### 4. 审批端（区 / 市招办）

| 领域 | 技术 |
|---|---|
| UI 组件 | Ant Design 5 |
| 布局 | Layout + Menu |
| 表格 | Table / ProTable |
| 功能 | 列表筛选、状态流转、材料预览 |
| 特权 | 调整学区、升级复核 |

---

### 5. 前端工程结构（示意）

frontend/
├─ src/
│ ├─ api/ # 后端 API 封装
│ ├─ store/ # Zustand
│ ├─ schemas/ # Zod 校验
│ ├─ layouts/
│ │ ├─ MobileLayout.tsx
│ │ └─ AdminLayout.tsx
│ ├─ pages/
│ │ ├─ mobile/ # 申报端
│ │ └─ admin/ # 审批端
│ ├─ components/
│ └─ router.tsx
└─ vite.config.ts

---


---

## 四、前后端契合点（设计优势）

| 后端 | 前端 |
|---|---|
| Pydantic Schema | Zod Schema |
| Application 状态机 | 页面/按钮权限 |
| ValidationRun / Step | 时间轴展示 |
| 材料证据链 | 在线预览 + 水印 |
| 审计日志 | 操作记录展示 |

---

## 五、适用于 Cursor 的开发方式

### 推荐使用方式
- 使用 Cursor + skills 先生成：
  - 后端项目骨架
  - 前端项目骨架
- 再逐模块填充真实业务逻辑

### 技术栈特点
- 强结构、低魔法
- 非低代码，但非常适合“AI 辅助编程”
- 适合个人长期维护与演进

---

## 六、总结

本技术栈满足以下要求：
- ✅ 政务场景可接受
- ✅ 支持复杂规则与外部接口
- ✅ 支持 PC + 移动端
- ✅ 可独立开发、可逐步落地
- ✅ 对 Cursor / AI 编程极其友好

推荐作为本项目的**长期主线技术方案**。
