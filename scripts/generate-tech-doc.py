#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成护薪平台技术架构分析文档
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE

def add_heading(doc, text, level=1):
    """添加标题"""
    heading = doc.add_heading(text, level=level)
    return heading

def add_paragraph(doc, text, bold=False):
    """添加段落"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    return p

def create_table(doc, headers, rows):
    """创建表格"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    
    # 表头
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
        for paragraph in header_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    # 数据行
    for row_idx, row_data in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        for col_idx, cell_data in enumerate(row_data):
            row_cells[col_idx].text = str(cell_data)
    
    return table

def main():
    doc = Document()
    
    # ============ 文档标题 ============
    title = doc.add_heading('护薪平台技术架构分析', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 副标题
    subtitle = doc.add_paragraph('检察支持起诉智能平台')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()  # 空行
    
    # ============ 一、项目概述 ============
    add_heading(doc, '一、项目概述', 1)
    
    add_heading(doc, '1.1 项目背景', 2)
    doc.add_paragraph(
        '护薪平台是面向农民工群体的薪酬权益保障服务系统，基于检察机关支持起诉职能，'
        '整合智能法律咨询、欠薪线索填报、法律文书生成等核心功能，为农民工提供便捷、高效的维权服务。'
    )
    
    add_heading(doc, '1.2 项目目标', 2)
    goals = [
        '降低农民工维权门槛，提供7x24小时智能法律咨询服务',
        '简化欠薪线索填报流程，实现一键提交、实时追踪',
        '自动化法律文书生成，提高诉讼准备效率',
        '构建完整的案件管理闭环，支持全流程跟进'
    ]
    for goal in goals:
        doc.add_paragraph(goal, style='List Bullet')
    
    add_heading(doc, '1.3 核心功能模块', 2)
    
    # 功能模块表格
    module_headers = ['模块名称', '路由路径', '功能描述']
    module_rows = [
        ['线索填报', '/report', '农民工自主填报欠薪线索信息'],
        ['智能咨询', '/consult', 'AI智能法律咨询，实时解答维权问题'],
        ['文书生成', '/document', '一键生成民事起诉状等法律文书'],
        ['支持起诉', '/apply', '在线申请检察支持起诉'],
        ['案件查询', '/cases', '案件进度追踪查询']
    ]
    create_table(doc, module_headers, module_rows)
    doc.add_paragraph()
    
    # ============ 二、技术架构 ============
    add_heading(doc, '二、技术架构', 1)
    
    add_heading(doc, '2.1 整体架构', 2)
    doc.add_paragraph(
        '平台采用前后端分离架构，基于Next.js 16 App Router构建服务端渲染应用，'
        '集成Supabase作为后端即服务(BaaS)平台，LLM服务提供智能咨询能力。'
    )
    
    # 架构图（文字版）
    arch_text = '''
┌─────────────────────────────────────────────────────────────────┐
│                        客户端层 (Browser)                         │
│   ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐           │
│   │  线索   │  │  智能   │  │  文书   │  │  支持   │           │
│   │  填报   │  │  咨询   │  │  生成   │  │  起诉   │           │
│   └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘           │
└────────┼───────────┼───────────┼───────────┼────────────────────┘
         │           │           │           │
┌────────▼───────────▼───────────▼───────────▼────────────────────┐
│                      Next.js 16 (App Router)                     │
│   ┌─────────────────────────────────────────────────────┐       │
│   │                    API Routes                         │       │
│   │  /api/consult  /api/reports  /api/documents  /api/apply │       │
│   └─────────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│    Supabase     │  │  LLM Service    │  │   S3 Storage    │
│   (Database)    │  │ (coze-coding)   │  │   (Object)     │
│                 │  │                 │  │                 │
│  - reports      │  │  - 智能咨询     │  │  - Excel文件   │
│  - applications │  │  - 文书生成     │  │  - 文档存储    │
│  - documents    │  │  - 流式输出     │  │  - 知识库      │
└─────────────────┘  └─────────────────┘  └─────────────────┘
'''
    p = doc.add_paragraph()
    run = p.add_run(arch_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(8)
    
    add_heading(doc, '2.2 技术栈详情', 2)
    
    # 技术栈表格
    tech_headers = ['类别', '技术选型', '版本', '说明']
    tech_rows = [
        ['前端框架', 'Next.js', '16.1.1', 'App Router服务端渲染'],
        ['UI框架', 'React', '19.2.3', '核心视图库'],
        ['开发语言', 'TypeScript', '5.x', '类型安全'],
        ['UI组件库', 'shadcn/ui', '-', '基于Radix UI'],
        ['样式方案', 'Tailwind CSS', '4', '原子化CSS'],
        ['后端服务', 'Supabase', '2.95.3', 'PostgreSQL + Auth'],
        ['LLM服务', 'coze-coding-dev-sdk', '0.7.18', '豆包Seed模型'],
        ['对象存储', 'AWS S3 SDK', '3.958.0', '文档与知识库存储'],
        ['表单验证', 'react-hook-form + zod', '7.70 / 4.3', '类型安全表单'],
        ['Excel解析', 'xlsx', '0.18.5', '知识库数据处理']
    ]
    create_table(doc, tech_headers, tech_rows)
    doc.add_paragraph()
    
    # ============ 三、核心模块设计 ============
    add_heading(doc, '三、核心模块设计', 1)
    
    add_heading(doc, '3.1 智能咨询模块 (/api/consult)', 2)
    
    doc.add_paragraph('【架构特点】')
    features = [
        'SSE流式输出：采用Server-Sent Events协议，实现AI回复的实时打字机效果',
        '知识库集成：每次咨询自动下载并解析Excel知识库文件，作为参考上下文',
        '案例库支持：动态获取数据库中的参考案例，增强回答的专业性',
        '会话管理：支持多轮对话上下文，保持咨询连贯性'
    ]
    for f in features:
        doc.add_paragraph(f, style='List Bullet')
    
    doc.add_paragraph('【核心流程】')
    flow = '''
1. 接收用户咨询请求 → 2. 下载解析Excel知识库 → 3. 获取数据库案例库
    → 4. 构建系统提示词(含参考内容) → 5. 调用LLM流式生成 → 6. SSE推送至前端
'''
    doc.add_paragraph(flow)
    
    doc.add_paragraph('【关键代码片段】')
    code = '''
// SSE流式输出核心实现
const stream = client.stream(messages, {
    model: 'doubao-seed-2.0-lite-260215',
    temperature: 0.7,
    streaming: true
});

const readableStream = new ReadableStream({
    async start(controller) {
        for await (const chunk of stream) {
            if (chunk.content) {
                const data = \`data: \${JSON.stringify({ content: chunk.content })}\\n\\n\`;
                controller.enqueue(encoder.encode(data));
            }
        }
        controller.enqueue(encoder.encode('data: [DONE]\\n\\n'));
        controller.close();
    }
});
'''
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    
    add_heading(doc, '3.2 线索填报模块 (/api/reports)', 2)
    
    doc.add_paragraph('【数据流程】')
    report_flow = [
        '前端表单收集：姓名、手机号、公司信息、欠薪金额、欠薪时长等',
        '客户端验证：手机号格式、必填项检查',
        '服务端处理：生成线索编号(XC+日期+随机数)，写入数据库',
        '状态流转：pending → processing → resolved'
    ]
    for f in report_flow:
        doc.add_paragraph(f, style='List Bullet')
    
    doc.add_paragraph('【数据库表结构-reports】')
    report_headers = ['字段名', '类型', '说明']
    report_rows = [
        ['id', 'SERIAL', '主键'],
        ['report_number', 'VARCHAR(20)', '线索编号'],
        ['name', 'VARCHAR(50)', '农民工姓名'],
        ['phone', 'VARCHAR(11)', '手机号'],
        ['id_card', 'VARCHAR(18)', '身份证号'],
        ['company_name', 'VARCHAR(200)', '公司名称'],
        ['company_address', 'VARCHAR(500)', '公司地址'],
        ['owed_amount', 'DECIMAL(12,2)', '欠薪金额'],
        ['owed_months', 'INT', '欠薪月数'],
        ['worker_count', 'INT', '涉及人数'],
        ['description', 'TEXT', '情况描述'],
        ['evidence', 'TEXT', '证据清单'],
        ['status', 'VARCHAR(20)', '处理状态'],
        ['created_at', 'TIMESTAMP', '创建时间']
    ]
    create_table(doc, report_headers, report_rows)
    doc.add_paragraph()
    
    add_heading(doc, '3.3 文书生成模块 (/api/document/generate)', 2)
    
    doc.add_paragraph('【支持文书类型】')
    doc_types = [
        '民事起诉状：标准的劳动争议民事诉讼文书',
        '支持起诉申请书：申请检察院支持起诉的专用文书',
        '劳动争议申请书：劳动仲裁阶段的文书'
    ]
    for t in doc_types:
        doc.add_paragraph(t, style='List Bullet')
    
    doc.add_paragraph('【生成流程】')
    gen_flow = [
        '收集用户表单信息（姓名、公司、金额、时间线等）',
        '根据文书类型选择专用提示词模板',
        '获取相关参考案例作为上下文',
        '调用LLM生成专业法律文书',
        '保存文书至数据库和对象存储'
    ]
    for f in gen_flow:
        doc.add_paragraph(f, style='List Bullet')
    
    # ============ 四、数据库设计 ============
    add_heading(doc, '四、数据库设计', 1)
    
    add_heading(doc, '4.1 数据库选型', 2)
    doc.add_paragraph(
        '平台使用Supabase（托管式PostgreSQL）作为主数据库，兼顾关系型数据存储能力'
        '与便捷的RESTful/实时订阅API。'
    )
    
    add_heading(doc, '4.2 核心数据表', 2)
    
    tables_info = [
        ('admins', '管理员账号', ['id', 'username', 'password_hash', 'role', 'created_at']),
        ('announcements', '系统公告', ['id', 'title', 'content', 'category', 'is_published', 'created_at']),
        ('reports', '欠薪线索', ['id', 'report_number', 'name', 'phone', 'company_name', 'owed_amount', 'status']),
        ('applications', '支持起诉申请', ['id', 'name', 'phone', 'company', 'amount', 'type', 'status']),
        ('documents', '生成的文书', ['id', 'document_type', 'document_content', 'applicant_name', 'created_at']),
        ('consultations', '咨询记录', ['id', 'session_id', 'user_question', 'ai_response', 'created_at']),
        ('cases', '案件库', ['id', 'case_number', 'case_type', 'summary', 'full_text', 'result']),
        ('knowledge_base', '知识库', ['id', 'category', 'case_type', 'summary', 'full_text', 'is_active']),
        ('templates', '文书模板', ['id', 'name', 'template_type', 'content', 'is_default']),
        ('settings', '系统设置', ['id', 'key', 'value', 'updated_at']),
        ('notifications', '通知记录', ['id', 'type', 'title', 'content', 'is_read', 'created_at'])
    ]
    
    for table_name, table_desc, fields in tables_info:
        p = doc.add_paragraph()
        run = p.add_run(f'表: {table_name} - {table_desc}')
        run.bold = True
        doc.add_paragraph('字段: ' + ', '.join(fields), style='List Bullet')
    
    # ============ 五、API接口设计 ============
    add_heading(doc, '五、API接口设计', 1)
    
    add_heading(doc, '5.1 公开接口', 2)
    pub_headers = ['接口路径', '方法', '描述']
    pub_rows = [
        ['/api/consult', 'POST', '智能法律咨询 (SSE流式输出)'],
        ['/api/reports', 'GET/POST', '线索列表查询/创建线索'],
        ['/api/reports/[id]', 'GET', '线索详情查询'],
        ['/api/announcements', 'GET', '公告列表查询'],
        ['/api/apply', 'POST', '提交支持起诉申请'],
        ['/api/document/generate', 'POST', '生成法律文书'],
        ['/api/documents', 'GET', '查询已生成文书']
    ]
    create_table(doc, pub_headers, pub_rows)
    doc.add_paragraph()
    
    add_heading(doc, '5.2 后台管理接口', 2)
    admin_headers = ['接口路径', '方法', '描述']
    admin_rows = [
        ['/api/admin/login', 'POST', '管理员登录'],
        ['/api/admin/data', 'GET', '数据统计面板'],
        ['/api/admin/reports', 'GET/PUT', '线索管理/状态更新'],
        ['/api/admin/applications', 'GET/PUT', '申请管理/审核'],
        ['/api/admin/documents', 'GET/DELETE', '文书管理'],
        ['/api/admin/consultations', 'GET', '咨询记录查询'],
        ['/api/admin/cases', 'GET/POST', '案件库管理'],
        ['/api/admin/templates', 'GET/POST/PUT', '模板管理'],
        ['/api/admin/settings', 'GET/PUT', '系统设置'],
        ['/api/admin/knowledge', 'GET/POST', '知识库管理']
    ]
    create_table(doc, admin_headers, admin_rows)
    doc.add_paragraph()
    
    # ============ 六、安全设计 ============
    add_heading(doc, '六、安全设计', 1)
    
    add_heading(doc, '6.1 认证授权', 2)
    auth_points = [
        '后台管理：Session-based认证，密码使用bcrypt哈希存储',
        'API访问：Supabase Anon Key用于公开接口，Service Role Key仅服务端使用',
        '环境隔离：敏感配置(数据库凭证、API密钥)通过环境变量管理'
    ]
    for p in auth_points:
        doc.add_paragraph(p, style='List Bullet')
    
    add_heading(doc, '6.2 数据安全', 2)
    data_security = [
        '输入验证：服务端双重校验，防止SQL注入和XSS攻击',
        '敏感信息：身份证号、手机号等隐私字段脱敏展示',
        '传输安全：全站HTTPS，阻止中间人攻击'
    ]
    for s in data_security:
        doc.add_paragraph(s, style='List Bullet')
    
    add_heading(doc, '6.3 Hydration安全', 2)
    doc.add_paragraph(
        '遵循Next.js最佳实践，动态内容使用"use client" + useEffect + useState模式，'
        '避免SSR/CSR不一致导致的Hydration错误。'
    )
    
    # ============ 七、部署架构 ============
    add_heading(doc, '七、部署架构', 1)
    
    add_heading(doc, '7.1 部署环境', 2)
    deploy_headers = ['环境', '说明', '关键配置']
    deploy_rows = [
        ['开发环境', '本地调试', 'pnpm dev, localhost:5000'],
        ['生产环境', '云端部署', 'pnpm start, 5000端口']
    ]
    create_table(doc, deploy_headers, deploy_rows)
    doc.add_paragraph()
    
    add_heading(doc, '7.2 环境变量', 2)
    env_headers = ['变量名', '说明', '示例']
    env_rows = [
        ['COZE_SUPABASE_URL', 'Supabase项目地址', 'https://xxx.supabase.co'],
        ['COZE_SUPABASE_ANON_KEY', 'Supabase匿名密钥', 'eyJhbG...'],
        ['COZE_SUPABASE_SERVICE_ROLE_KEY', 'Supabase服务端密钥', 'eyJhbG...'],
        ['COZE_BUCKET_ENDPOINT_URL', '对象存储端点', 'https://oss.cn-beijing...'],
        ['COZE_BUCKET_NAME', '对象存储桶名', 'project-bucket'],
        ['DEPLOY_RUN_PORT', '服务监听端口', '5000']
    ]
    create_table(doc, env_headers, env_rows)
    doc.add_paragraph()
    
    # ============ 八、性能优化 ============
    add_heading(doc, '八、性能优化策略', 1)
    
    add_heading(doc, '8.1 首屏加载优化', 2)
    perf1 = [
        'LLM/AI图片资源使用ReactDOM.preconnect预连接',
        '非首屏组件动态导入(Dynamic Import)',
        '图片使用WebP/AVIF格式，配合fetchpriority="high"'
    ]
    for p in perf1:
        doc.add_paragraph(p, style='List Bullet')
    
    add_heading(doc, '8.2 运行时性能', 2)
    perf2 = [
        '高频事件(输入/搜索)防抖处理',
        '长列表使用虚拟滚动优化',
        '知识库内容1小时缓存，减少存储IO'
    ]
    for p in perf2:
        doc.add_paragraph(p, style='List Bullet')
    
    add_heading(doc, '8.3 CLS优化', 2)
    doc.add_paragraph(
        '所有图片指定width/height或aspect-ratio，动态内容预留空间，'
        '字体使用font-display:swap避免字体加载阻塞渲染。'
    )
    
    # ============ 九、目录结构 ============
    add_heading(doc, '九、项目目录结构', 1)
    
    structure = '''
projects/
├── public/                     # 静态资源
├── scripts/                     # 构建脚本
│   ├── build.sh                 # 构建脚本
│   ├── dev.sh                   # 开发启动脚本
│   ├── start.sh                 # 生产启动脚本
│   └── *.ts                     # 工具脚本
├── src/
│   ├── app/                     # Next.js App Router
│   │   ├── (public)/            # 公开页面组
│   │   │   ├── page.tsx         # 首页
│   │   │   ├── report/          # 线索填报
│   │   │   ├── consult/         # 智能咨询
│   │   │   ├── document/        # 文书生成
│   │   │   ├── apply/           # 支持起诉
│   │   │   └── cases/           # 案件查询
│   │   ├── admin/               # 后台管理
│   │   │   ├── login/           # 登录页
│   │   │   └── dashboard/       # 管理面板
│   │   └── api/                 # API Routes
│   │       ├── consult/         # 智能咨询API
│   │       ├── reports/         # 线索API
│   │       ├── document/        # 文书API
│   │       ├── apply/           # 申请API
│   │       └── admin/           # 管理API
│   ├── components/              # 业务组件
│   │   ├── navigation.tsx        # 导航栏
│   │   ├── footer.tsx           # 页脚
│   │   └── ui/                   # shadcn/ui组件库
│   ├── hooks/                    # 自定义Hooks
│   ├── lib/                      # 工具库
│   │   └── utils.ts              # cn()等工具函数
│   └── storage/                  # 存储层
│       ├── database/             # 数据库客户端
│       └── s3-storage.ts         # S3存储封装
├── next.config.ts                # Next.js配置
├── package.json                  # 依赖管理
├── tsconfig.json                 # TypeScript配置
└── .coze                         # Coze部署配置
'''
    p = doc.add_paragraph()
    run = p.add_run(structure)
    run.font.name = 'Courier New'
    run.font.size = Pt(8)
    
    # ============ 十、总结与展望 ============
    add_heading(doc, '十、总结与展望', 1)
    
    doc.add_paragraph(
        '护薪平台基于现代化的技术栈构建，整合了AI智能服务与传统法律服务，'
        '为农民工群体提供了便捷、高效的薪酬权益保障渠道。平台具备以下特点：'
    )
    
    summary = [
        '技术选型现代化：Next.js 16 + React 19 + TypeScript主流技术栈',
        'AI能力深度集成：流式输出、知识库增强、专业法律提示词',
        '数据持久化可靠：Supabase托管数据库，保证数据安全',
        '用户体验优先：响应式设计、表单验证、Hydration安全',
        '代码质量保障：ESLint + TypeScript类型检查 + 统一代码风格'
    ]
    for s in summary:
        doc.add_paragraph(s, style='List Bullet')
    
    doc.add_paragraph()
    doc.add_paragraph('【后续优化方向】')
    future = [
        '引入RAG增强检索，精准匹配法律条款',
        '增加微信/短信通知推送，提升用户触达',
        '对接真实法律援助资源，实现一键转介',
        '构建案例大数据分析，辅助政策制定'
    ]
    for f in future:
        doc.add_paragraph(f, style='List Bullet')
    
    # 保存文档
    output_path = '/workspace/projects/assets/第四部分 技术架构与分析_已填写.docx'
    doc.save(output_path)
    print(f'文档已生成: {output_path}')

if __name__ == '__main__':
    main()
