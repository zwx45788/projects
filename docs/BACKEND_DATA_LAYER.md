# 数据层与运行环境

## 双存储现状（刻意保留，但需知边界）

| 能力 | 当前实现 | 环境变量 |
|------|----------|----------|
| 线索 `reports` | PostgreSQL（`pg` Pool） | `DATABASE_URL` 或 `PGDATABASE_URL`（见 `src/storage/database/pg-pool.ts`） |
| 申请 `applications`、后台多数表 | Supabase JS | `COZE_SUPABASE_URL`、`COZE_SUPABASE_ANON_KEY`、可选 `COZE_SUPABASE_SERVICE_ROLE_KEY` |

**原则**：在未做全量数据迁移前，**不强制合并为单一客户端**。新功能应优先与已有表所在栈一致（线索走 pg，申请走 Supabase），避免双写。

## 推荐迁移（可选，用于编号入库与查询）

以下 SQL 需在**对应数据库**执行（PostgreSQL 用于 `reports`；Supabase SQL Editor 用于 `applications`，若列已存在可跳过）。

文件：[scripts/sql/001_report_and_application_numbers.sql](../scripts/sql/001_report_and_application_numbers.sql)

执行后：

- 线索公开查询可按 `reportNumber` 精确匹配 `reports.report_number`。
- 申请公开查询可按 `application_number` 精确匹配（与 API GET 一致）。

未执行迁移时：应用仍会写入 `supporting_documents` JSON 中的冗余字段；部分查询仅手机号可靠，详见各 API 实现中的降级说明。

## 文书 / 咨询相关

- 文书生成、咨询记录等依赖 Supabase 与 LLM；对象存储见项目内 S3 相关配置。
- 咨询接口中 S3 知识库 Excel 需有效凭证与 `COZE_BUCKET_*` 环境变量，否则该路静默失败，不影响主对话流。
