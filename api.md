# 护薪平台接口文档

## 1. 文档说明

- 适用项目：护薪平台（Next.js App Router）
- 文档范围：src/app/api 下全部路由
- 建议调用约定：默认使用 application/json；上传接口使用 multipart/form-data
- 时区与时间：返回时间字段通常为 ISO 8601 字符串

## 2. 通用约定

### 2.1 鉴权

- 公开接口：无需登录
- 管理接口：依赖 Cookie 中的 admin_token

### 2.2 响应风格

当前代码并未做到完全统一，存在两种风格：

1) 标准风格（多数接口）

- 成功：
  - success: true
  - data: 任意结构
  - message: 可选
- 失败：
  - success: false 或 error 字段

2) 简化风格（少量接口）

- 成功：直接返回业务对象
- 失败：error 字段

建议新实现统一为：

- 成功：{ success: true, data, message? }
- 失败：{ success: false, error, code? }

---

## 3. 公开接口

## 3.1 公告

### GET /api/announcements

用途：获取公告列表

Query 参数：

- limit: number，默认 20
- offset: number，默认 0
- published_only: boolean，默认 true
- banner_only: boolean
- featured_only: boolean
- category: string
- search: string（标题/内容/摘要模糊搜索）
- sortBy: created_at | updated_at | sort_order | title（默认 created_at）
- sortOrder: ASC | DESC（默认 DESC）

成功响应：

- success: true
- data: 公告数组
- pagination: { total, limit, offset, hasMore }

失败响应：

- 500: { success: false, error: 获取公告列表失败 }

备注：

- image_url 若为 S3 key，会被转换为 7 天签名 URL

### POST /api/announcements

用途：创建公告

Body 参数：

- 必填：title, content
- 可选：summary, category, is_published, image_url, author, is_top, is_banner, sort_order

成功响应：

- success: true
- data: 创建后的公告对象

失败响应：

- 400: { success: false, error: 标题和内容不能为空 }
- 500: { success: false, error: 创建公告失败 }

### GET /api/announcements/[id]

用途：获取公告详情

Path 参数：

- id: string

成功响应：

- success: true
- data: 公告对象

失败响应：

- 404: { success: false, error: 公告不存在 }
- 500: { success: false, error: 获取公告详情失败 }

### PUT /api/announcements/[id]

用途：更新公告

Path 参数：

- id: string

Body 参数：

- 可选：title, content, summary, category, is_published, image_url, author, is_top, is_banner, sort_order

成功响应：

- success: true
- data: 更新后的公告对象

失败响应：

- 404: { success: false, error: 公告不存在 }
- 500: { success: false, error: 更新公告失败 }

### DELETE /api/announcements/[id]

用途：删除公告

Path 参数：

- id: string

成功响应：

- success: true

失败响应：

- 404: { success: false, error: 公告不存在 }
- 500: { success: false, error: 删除公告失败 }

### PATCH /api/announcements/[id]

用途：快速更新状态

Body 参数：

- action: status | top | banner
- value: boolean（默认 true）

成功响应：

- success: true
- data: 更新后的公告对象

失败响应：

- 400: 缺少操作类型 / 未知操作类型
- 404: 公告不存在
- 500: 更新公告状态失败

---

## 3.2 线索填报

### POST /api/reports

用途：创建线索

Body 参数：

- 必填：name, phone, companyName 或 company_name
- 可选：
  - idCard 或 id_card
  - companyAddress 或 company_address
  - owedAmount 或 owed_amount
  - owedMonths 或 owed_months（默认 1）
  - workerCount 或 worker_count（默认 1）
  - description
  - evidence
  - hasEvidence

成功响应：

- success: true
- data: { id, reportNumber, name, phone, companyName, owedAmount, status, createdAt }
- message: 线索提交成功

失败响应：

- 400: 姓名、手机号和公司名称不能为空
- 400: 请输入正确的手机号码
- 500: 提交失败，请稍后重试

备注：

- reportNumber 格式：XC + YYYYMMDD + 4 位随机数

### GET /api/reports

用途：查询线索

Query 参数（至少一个）：

- phone
- reportNumber

成功响应：

- success: true
- data: 线索数组（name 已脱敏）

失败响应：

- 400: 请提供手机号或线索编号
- 500: 查询失败

---

## 3.3 在线申请

### POST /api/apply

用途：提交申请

Body 参数：

- 必填：applicant_name, applicant_phone, application_type
- 可选：applicant_id_card, case_brief, owed_amount

成功响应：

- success: true
- data: { id, applicant_name, applicant_phone, application_type, status, created_at }
- message: 申请提交成功

失败响应：

- 400: 请填写完整的申请信息
- 500: 提交申请失败，请稍后重试

### GET /api/apply

用途：查询申请

Query 参数（至少一个）：

- phone
- application_number

成功响应：

- success: true
- data: 申请数组

失败响应：

- 400: 请提供手机号或申请编号
- 500: 查询失败，请稍后重试

---

## 3.4 案件查询

### GET /api/cases

用途：获取公开案件列表（脱敏）

成功响应：

- success: true
- data: 案件数组
- total: number

失败响应：

- 500: { error: 获取案件失败 }

备注：

- plaintiff_name 会脱敏为 首字 + * + 末字

---

## 3.5 智能咨询

### POST /api/consult

用途：法律咨询（SSE 流）

Body 参数（两种格式）

1) 单条：

- message: string

2) 多轮：

- messages: [{ role, content }]

成功响应：

- Content-Type: text/event-stream
- 数据帧示例：
  - data: {"content":"..."}
  - data: [DONE]

失败响应：

- 500: { error: 服务暂时不可用，请稍后重试 }

备注：

- 内置知识来源：Excel + knowledge_base 表
- 响应结束后会保存咨询记录

---

## 3.6 咨询记录

### GET /api/consultations

用途：获取咨询记录（公开）

Query 参数：

- page: 默认 1
- pageSize: 默认 20
- search: 按 user_question 模糊搜索

成功响应：

- success: true
- data: 数组
- total, page, pageSize, totalPages

失败响应：

- 500: 获取失败 / 服务器错误

---

## 3.7 文书相关

### GET /api/document

用途：文书列表

Query 参数：

- type: 文书类型过滤

成功响应：

- success: true
- data: 文书数组
- total: number

失败响应：

- 500: 服务器错误

### POST /api/document

用途：生成并保存文书

Body 参数：

- 必填：document_type, applicant_name
- 可选：applicant_phone, case_description, salary_info, employer_info

成功响应：

- success: true
- data: 文书对象（含可选 file_key、download_url）
- message: 文书生成成功

失败响应：

- 500: 服务器错误

### POST /api/document/generate

用途：AI 文书生成（对接前台文书页）

Body 参数：

- 支持两种格式：
  1) 前端嵌套格式：{ type, data: { plaintiffName, ... } }
  2) 平铺格式：{ name, phone, companyName, owedAmount, workPeriod, hasContract, hasEvidence, description, documentType }

最小校验：

- name
- companyName
- owedAmount

成功响应：

- success: true
- data: { document, document_id, document_type, category, file_key, download_url }
- message: 文书生成成功

失败响应：

- 400: 请填写必要的姓名、欠薪金额等信息
- 500: 生成文书失败 / 服务器错误，请稍后重试

### POST /api/document/chat

用途：文书助手对话（非流式）

Body 参数：

- messages: [{ role: user|assistant, content }]
- 可选：currentStep, formData

成功响应：

- success: true
- data: { content, step, legalReferences }

失败响应：

- 500: 服务暂时不可用，请稍后重试

### POST /api/documents

用途：模板式文书生成（兼容端点）

Body 参数：

- 必填：type
- 可选：variables, useTemplate

成功响应：

- success: true
- data: { docNumber, type, content, createdAt }

失败响应：

- 400: 请选择文书类型
- 500: 生成失败，请稍后重试

### POST /api/documents/generate

用途：兼容生成端点（与 /api/documents 类似）

Body 参数：

- 必填：type
- 可选：variables

成功响应：

- success: true
- data: { docNumber, type, content, createdAt }

失败响应：

- 400: 请选择文书类型
- 500: 生成失败，请稍后重试

---

## 3.8 上传

### POST /api/upload

用途：公开图片上传

Content-Type：multipart/form-data

Form 参数：

- 必填：file
- 可选：type（默认 announcement）

限制：

- 类型：jpeg/png/gif/webp
- 大小：<= 5MB

成功响应：

- success: true
- data: { key, url, fileName, fileSize, fileType }

失败响应：

- 400: 没有上传文件 / 不支持的图片格式 / 图片大小不能超过 5MB
- 500: 上传文件失败

---

## 3.9 知识库

### GET /api/knowledge

用途：获取知识库条目（咨询用）

Query 参数：

- q: 搜索关键词

成功响应：

- success: true
- data: [{ title, content, category, tags }]

失败响应：

- 当前实现失败也返回 success: false, data: []（不抛 500）

### POST /api/knowledge-base

用途：从 assets/数据源 导入 markdown 到知识库

成功响应：

- success: true
- data: { total, categories }
- message: 成功加载 N 个案例到知识库

失败响应：

- 500: { success: false, error, message }

### GET /api/knowledge-base

用途：按条件查询知识库

Query 参数：

- category
- case_type

成功响应：

- success: true
- data: 数组
- total: number

失败响应：

- 500: { success: false, error }

---

## 4. 管理接口

说明：以下接口均要求 admin_token Cookie。

## 4.1 登录与会话

### GET /api/admin/login

用途：检查登录状态

响应：

- { authenticated, success }

### POST /api/admin/login

用途：管理员登录

Body 参数：

- 必填：password

成功响应：

- { success: true, token, authenticated: true }
- 同时设置 admin_token Cookie

失败响应：

- 400: 请输入密码
- 401: 密码错误
- 500: 服务器错误

### DELETE /api/admin/login

用途：退出登录（清除 admin_token Cookie）

---

## 4.2 数据总览

### GET /api/admin/data

用途：后台聚合数据

Query 参数：

- type: all | stats | reports | applications | documents | consultations
- page, pageSize
- status

成功响应：

- stats + 各业务列表（按 type 返回）

失败响应：

- 401: 未授权
- 500: 数据库连接失败等

### PUT /api/admin/data

用途：后台数据更新（按实现逻辑执行）

---

## 4.3 公告管理

### GET /api/admin/announcements
### POST /api/admin/announcements
### PUT /api/admin/announcements
### DELETE /api/admin/announcements

说明：

- GET 支持 page/pageSize/category
- PUT 需要 id 与更新字段
- DELETE 通过 query id 删除

---

## 4.4 线索管理

### GET /api/admin/reports
### PUT /api/admin/reports
### DELETE /api/admin/reports

说明：

- GET 支持 page/pageSize/status/search
- PUT 常见用于状态更新（id + status）
- DELETE 通过 query id 删除

---

## 4.5 申请管理

### GET /api/admin/applications
### PUT /api/admin/applications
### DELETE /api/admin/applications

说明：

- GET 支持分页、状态、搜索
- PUT/DELETE 以 id 为主键操作

---

## 4.6 文书管理

### GET /api/admin/documents
### DELETE /api/admin/documents

说明：

- GET 支持分页与过滤
- DELETE 按 id 删除记录

---

## 4.7 咨询管理

### GET /api/admin/consultations
### DELETE /api/admin/consultations

说明：

- GET 支持分页与搜索
- DELETE 按 id 删除

---

## 4.8 文件管理

### GET /api/admin/files
### POST /api/admin/files
### DELETE /api/admin/files/[id]

说明：

- GET 支持 case_id 与分页
- POST 为文件元数据入库
- [id] DELETE 仅删除数据库记录，不删除对象存储实体

### POST /api/admin/upload-image

说明：

- 管理端图片上传（<= 10MB）

---

## 4.9 案件管理

### GET /api/admin/cases
### POST /api/admin/cases
### GET /api/admin/cases/[id]
### PUT /api/admin/cases/[id]
### DELETE /api/admin/cases/[id]

说明：

- GET 支持分页、状态、搜索
- POST 必填 case_number、plaintiff_name
- [id] 接口支持详情、更新、删除

---

## 4.10 知识库管理

### GET /api/admin/knowledge
### POST /api/admin/knowledge
### GET /api/admin/knowledge/[id]
### PUT /api/admin/knowledge/[id]
### DELETE /api/admin/knowledge/[id]

说明：

- 列表支持 page/pageSize/category/search/is_active
- 新增常见必填为 case_number

---

## 4.11 模板管理

### GET /api/admin/templates
### POST /api/admin/templates
### GET /api/admin/templates/[id]
### PUT /api/admin/templates/[id]
### DELETE /api/admin/templates/[id]

说明：

- 列表支持 type 过滤
- 创建常见必填：name、type
- variables 字段通常为 JSON 数组

---

## 4.12 系统设置

### GET /api/admin/settings
### PUT /api/admin/settings

说明：

- GET 返回 settings 与最近操作日志
- PUT 支持批量更新：{ settings: [{ key, value }] }

---

## 4.13 通知管理

### GET /api/admin/notifications
### POST /api/admin/notifications

说明：

- POST 常见必填：title、content
- 当前实现主要是入库记录，真实发送链路尚未落地

---

## 5. 兼容与迁移注意事项

1. 字段命名混用

- 公开接口存在 camelCase 与 snake_case 混用（例如 reports）
- 建议在新后端统一输入映射层

2. 文书端点重复

- /api/document
- /api/document/generate
- /api/documents
- /api/documents/generate

建议对前台冻结一个主入口，其他保留兼容期后下线

3. 鉴权一致性

- 公开 /api/announcements/[id] 的 PUT/DELETE/PATCH 当前无管理员鉴权
- 若上线生产，建议收敛到 admin 命名空间

4. 错误风格不统一

- 建议统一到 success/data/error 结构并补充 code 字段

5. 申请与前台字段差异

- 前台页面可能传 unpaid_amount 等字段
- 后端 /api/apply 当前消费 owed_amount
- 建议做双字段兼容映射

---

## 6. 联调建议

- 首轮联调先覆盖公开 6 核心端点：
  - /api/consult
  - /api/reports
  - /api/apply
  - /api/document/generate
  - /api/announcements
  - /api/upload

- 管理端按模块逐步回归：登录 -> 数据总览 -> 线索/申请 -> 案件 -> 模板/知识库

- 发布前最小检查：
  - SSE 流正常结束（[DONE]）
  - 表单错误能返回明确提示
  - 上传大小和类型限制生效
  - 管理端未登录访问返回 401
