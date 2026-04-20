# Frontend Design Spec (AI-First)

## metadata
doc_type: frontend_design_spec
doc_version: 1.0.0
updated_at: 2026-04-17
project_name: 护薪平台
framework: nextjs_app_router
language: typescript
ui_system: shadcn_ui + tailwindcss_v4
primary_goal: 在不破坏现有业务流程的前提下支持前端稳定迭代与后端可替换

## system_identity
product_domain: 检察支持起诉与农民工欠薪维权服务
user_roles: public_user, admin_user
current_auth_state:
- public_user: 匿名访问，无注册登录
- admin_user: 仅管理员登录（cookie 会话）
core_user_flows:
- 公告浏览
- 智能咨询
- 线索填报
- 文书生成
- 支持起诉申请
non_goals:
- 当前版本不提供普通用户账号体系
- 当前版本不提供完整案件查询前端页面

## source_of_truth_files
- [src/app/layout.tsx](src/app/layout.tsx)
- [src/app/globals.css](src/app/globals.css)
- [src/app/(public)/layout.tsx](src/app/(public)/layout.tsx)
- [src/app/(public)/page.tsx](src/app/(public)/page.tsx)
- [src/app/(public)/consult/page.tsx](src/app/(public)/consult/page.tsx)
- [src/app/(public)/report/page.tsx](src/app/(public)/report/page.tsx)
- [src/app/(public)/document/page.tsx](src/app/(public)/document/page.tsx)
- [src/app/(public)/apply/page.tsx](src/app/(public)/apply/page.tsx)
- [src/components/navigation.tsx](src/components/navigation.tsx)
- [src/components/footer.tsx](src/components/footer.tsx)
- [src/components/policy-popup.tsx](src/components/policy-popup.tsx)
- [src/components/announcement-list.tsx](src/components/announcement-list.tsx)
- [src/components/scrolling-announcement.tsx](src/components/scrolling-announcement.tsx)
- [src/components/markdown.tsx](src/components/markdown.tsx)
- [src/lib/api/announcements.ts](src/lib/api/announcements.ts)

## routing_map
| route_group | route_path | page_role | layout_dependency | auth_requirement |
|---|---|---|---|---|
| public | / | 首页与服务入口 | public_layout | none |
| public | /consult | 智能咨询 | public_layout | none |
| public | /report | 线索填报 | public_layout | none |
| public | /document | 文书生成 | public_layout | none |
| public | /apply | 支持起诉申请 | public_layout | none |
| admin | /admin | 管理入口页 | admin_layout | admin_cookie |
| admin | /admin/dashboard | 管理后台 | admin_layout | admin_cookie |

## layout_contracts
public_layout:
purpose: 统一公众端视觉骨架
includes: navigation, footer, policy_popup, main_slot
invariants:
- 必须包含导航与页脚
- 业务页面不重复实现全局壳层
failure_modes:
- hydration mismatch
fallback_behavior:
- 客户端 mounted 检查后渲染动态状态

admin_layout:
purpose: 隔离管理端，避免与公众端样式耦合
includes: children_only
invariants:
- 不引入 public_navigation/footer
failure_modes:
- 登录状态闪烁
fallback_behavior:
- 先 check auth 再切换页面态

## design_tokens
color_system:
- primary: emerald 系
- neutral: slate/gray 系
- danger: orange-red 系
typography:
- content_font: serif 中文字体优先（法律文书语境）
- ui_font: 无衬线中文字体
- code_font: monospace
spacing_scale: tailwind 默认 4px 基准
radius_scale:
- default_radius: 12px
- common_radius: 8px, 12px, 16px
shadow_style:
- card_shadow: 轻阴影 + hover 强化
- cta_shadow: 彩色投影（emerald tint）
motion_rules:
- hover_transition: 200-300ms
- loading_effect: shimmer
- entry_effect: slide_in_top
hard_constraints:
- 保持主色体系不漂移
- 组件圆角与阴影遵循全局 token，不做页面级随意覆盖

## shared_component_contracts
navigation:
purpose: 全局主导航与当前路由高亮
inputs: current_pathname, mobile_menu_state
outputs: route_navigation_event
invariants:
- sticky 顶部行为稳定
- 移动端菜单可开关
failure_modes:
- 首屏 hydration 高亮错误
fallback_behavior:
- mounted 后再应用 pathname 相关样式

footer:
purpose: 平台说明、快速入口、联系方式
inputs: static_content
outputs: route_link_click
invariants:
- 所有核心业务页可跳转
failure_modes:
- 链接失效
fallback_behavior:
- 保留最低限度信息区块与首页返回能力

policy_popup:
purpose: 首次访问政策同意
inputs: local_storage_flag
outputs: user_accept_or_reject
invariants:
- 未同意时需可见
- 同意状态持久化
failure_modes:
- local storage 不可用
fallback_behavior:
- 会话级显示，不阻断主流程

announcement_list:
purpose: 首页公告摘要展示
inputs: announcement_api_response
outputs: announcement_cards
invariants:
- 默认仅展示发布态公告
failure_modes:
- API 失败
fallback_behavior:
- 显示空状态或错误提示，不阻断首页其他内容

scrolling_announcement:
purpose: 公告滚动条
inputs: announcement_items
outputs: auto_scroll_or_manual_switch
invariants:
- 无障碍按钮可操作
failure_modes:
- 数据为空
fallback_behavior:
- 隐藏滚动条组件

markdown_renderer:
purpose: 咨询消息富文本渲染
inputs: markdown_text
outputs: styled_html
invariants:
- 标题、列表、引用、代码块样式一致
failure_modes:
- markdown 解析失败
fallback_behavior:
- 纯文本兜底渲染

## user_flow_contracts
consult_flow:
trigger: 用户发送问题
api_endpoint: /api/consult
interaction_pattern: SSE 流式增量输出
success_criteria:
- assistant 消息持续追加直至 DONE
- 输入区状态可恢复
failure_modes:
- network_error
- sse_parse_error
- abort_by_user
fallback_behavior:
- 显示失败消息或取消提示
- 保留历史消息，不清空会话

report_flow:
trigger: 用户完成多步表单并提交
api_endpoint: /api/reports
interaction_pattern: step_form + progress
success_criteria:
- 返回 success true
- 展示线索编号与提交时间
failure_modes:
- 参数校验失败
- 提交失败
fallback_behavior:
- 保留用户输入
- 可重试提交

document_flow:
trigger: 用户提交文书信息
api_endpoint: /api/document/generate
interaction_pattern: 表单提交后显示文书内容
success_criteria:
- 返回文书正文
- 支持复制与下载
failure_modes:
- 生成失败
- 网络异常
fallback_behavior:
- 本地模板生成兜底

apply_flow:
trigger: 用户提交支持起诉申请
api_endpoint: /api/apply
interaction_pattern: 单页表单 + 成功态
success_criteria:
- 返回申请记录
- 展示申请编号
failure_modes:
- 提交失败
fallback_behavior:
- 当前实现存在失败也显示提交成功的降级策略（需治理）

## api_dependency_matrix
must_keep_contracts:
- /api/consult: SSE 协议格式必须兼容
- /api/reports: success/data/error 外壳兼容
- /api/apply: success/data/error 外壳兼容
- /api/document/generate: 返回 document 字段兼容
- /api/announcements: 列表与分页结构兼容
- /api/upload: FormData 上传协议兼容
known_coupling_risks:
- 命名混用风险（camelCase 与 snake_case）
- apply 字段语义偏差风险（owed_amount 与 unpaid_amount）
- document 存在 API 降级分支，主备逻辑需保持一致

## responsive_accessibility_contracts
responsive_rules:
- breakpoints: sm, md, lg, xl
- mobile_nav: 折叠菜单必可用
- grid_scaling: 卡片布局需从单列平滑升到多列
accessibility_rules:
- 交互按钮必须有 aria-label 或可读文本
- focus-visible 样式不可移除
- 错误提示建议绑定 aria-invalid 与 aria-describedby
- 对动态动画应兼容 reduced-motion（待补强）

## risk_register
R1:
title: 匿名模式缺少用户账号体系
impact: 无法建立个人历史中心
mitigation: 后续引入手机号验证码登录与个人中心

R2:
title: API 字段命名不一致
impact: 联调与迁移成本高
mitigation: 增加 API 适配层，统一输出类型

R3:
title: 申请流程假成功降级
impact: 业务数据一致性风险
mitigation: 移除失败即成功策略，改为明确失败提示与重试

R4:
title: 咨询模块前后端耦合高
impact: 后端替换时易回归
mitigation: 冻结 SSE 协议与消息结构，建立回归样例集

## change_policy_for_ai_agents
allowed_changes:
- 公众端页面视觉优化
- 组件抽象与复用增强
- 可访问性增强
- API 调用封装优化
forbidden_changes:
- 未同步后端前禁止修改核心 API 契约
- 禁止移除咨询 SSE 协议
- 禁止破坏 public_layout 的全局骨架
required_checks_before_merge:
- pnpm lint
- pnpm ts-check
- pnpm build
- 人工回归 consult/report/document/apply 主流程

## execution_templates_for_ai
template_ui_iteration:
goal: 优化某页面视觉与交互
must_keep: API 契约、主流程成功态
steps:
- 读取对应 page 与共享组件
- 仅调整样式与局部交互
- 回归提交链路与错误链路

template_api_adapter:
goal: 降低页面对原始 fetch 的耦合
must_keep: 响应结构兼容
steps:
- 建立 lib/api 客户端函数
- 页面改为调用客户端函数
- 增加字段双写兼容映射

template_accessibility_fix:
goal: 提升键盘与读屏可用性
must_keep: 现有视觉主题
steps:
- 添加 aria 属性与错误关联
- 保留 focus-visible 样式
- 验证移动端与桌面端可操作性
