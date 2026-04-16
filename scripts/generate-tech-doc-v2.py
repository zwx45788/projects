#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成护薪平台技术架构分析文档 - 完整8大章节版
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_heading(doc, text, level=1):
    """添加标题"""
    return doc.add_heading(text, level=level)

def add_paragraph(doc, text):
    """添加段落"""
    return doc.add_paragraph(text)

def create_table(doc, headers, rows):
    """创建表格"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    
    header_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        header_cells[i].text = header
        for paragraph in header_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
    
    for row_idx, row_data in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        for col_idx, cell_data in enumerate(row_data):
            row_cells[col_idx].text = str(cell_data)
    
    return table

def add_code_block(doc, code):
    """添加代码块"""
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)

def main():
    doc = Document()
    
    # ============ 文档标题 ============
    title = doc.add_heading('第四部分 技术架构与分析', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('护薪平台 - 检察支持起诉智能平台')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # ============ 1. 总体技术架构设计 ============
    add_heading(doc, '1. 总体技术架构设计（顶层总览）', 1)
    
    add_heading(doc, '1.1 架构设计原则', 2)
    principles = [
        '高可用性原则：系统采用前后端分离架构，关键服务冗余部署，确保7×24小时稳定运行',
        '可扩展性原则：采用微内核+插件化设计，业务模块可插拔，支持功能灵活扩展',
        '安全合规性原则：遵循检察机关信息安全要求，实现数据分级分类保护',
        '用户友好性原则：针对农民工用户群体，采用极简交互设计，降低使用门槛',
        '智能化优先原则：AI大模型深度赋能全流程，实现智能咨询、自动文书生成'
    ]
    for p in principles:
        doc.add_paragraph(p, style='List Bullet')
    
    add_heading(doc, '1.2 整体分层架构', 2)
    
    layers = [
        ('表现层（Presentation Layer）', 'Next.js 16 App Router + React 19 + Tailwind CSS 4', '负责用户界面渲染、交互响应、状态管理'),
        ('业务逻辑层（Business Logic Layer）', 'Next.js API Routes + TypeScript', '处理业务规则、流程控制、接口编排'),
        ('AI服务层（AI Service Layer）', 'coze-coding-dev-sdk + LLMClient', '提供智能咨询、文书生成等AI能力'),
        ('数据访问层（Data Access Layer）', 'Supabase Client + S3 SDK', '封装数据操作，提供统一的数据访问接口'),
        ('基础设施层（Infrastructure Layer）', 'Supabase PostgreSQL + S3 Object Storage', '提供数据库存储、文件存储等基础设施')
    ]
    
    for layer_name, tech, desc in layers:
        p = doc.add_paragraph()
        run = p.add_run(f'{layer_name}\n')
        run.bold = True
        p.add_run(f'  技术选型：{tech}\n')
        p.add_run(f'  职能描述：{desc}')
    
    add_heading(doc, '1.3 系统部署架构', 2)
    
    deploy_arch = '''
┌──────────────────────────────────────────────────────────────────────────────┐
│                            用户访问层（Client Layer）                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │   PC浏览器   │  │   微信H5    │  │   手机浏览器  │  │   平板设备   │          │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘          │
└─────────┼────────────────┼────────────────┼────────────────┼─────────────────┘
          │                │                │                │
          └────────────────┴───────┬────────┴────────────────┘
                                  ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                          负载均衡层（Load Balancer）                           │
│                         Coze Platform Gateway                                 │
└────────────────────────────────┬─────────────────────────────────────────────┘
                                 │
┌────────────────────────────────▼─────────────────────────────────────────────┐
│                           应用服务层（Application Layer）                      │
│  ┌────────────────────────────────────────────────────────────────────┐     │
│  │                    Next.js 16 应用服务器集群                           │     │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐            │     │
│  │  │  Node 1  │  │  Node 2  │  │  Node 3  │  │  Node N  │            │     │
│  │  │ :5000    │  │ :5000    │  │ :5000    │  │ :5000    │            │     │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘            │     │
│  └────────────────────────────────────────────────────────────────────┘     │
└────────┬────────────────────────┬────────────────────────┬─────────────────────┘
         │                        │                        │
         ▼                        ▼                        ▼
┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│    Supabase    │    │   LLM Service │    │   S3 Storage   │
│   PostgreSQL   │    │ (豆包Seed模型) │    │  (对象存储)     │
│                │    │                │    │                │
│ • 业务数据     │    │ • AI智能咨询   │    │ • Excel知识库  │
│ • 用户数据     │    │ • 文书生成     │    │ • 生成文书     │
│ • 案件数据     │    │ • 流式输出     │    │ • 文件附件     │
└────────────────┘    └────────────────┘    └────────────────┘
'''
    p = doc.add_paragraph()
    run = p.add_run(deploy_arch)
    run.font.name = 'Courier New'
    run.font.size = Pt(7)
    
    # ============ 2. 核心技术选型 ============
    add_heading(doc, '2. 核心技术选型（关键技术+选型理由）', 1)
    
    add_heading(doc, '2.1 AI大模型技术', 2)
    
    doc.add_paragraph('【技术选型】')
    ai_tech = [
        '大模型服务：coze-coding-dev-sdk（集成豆包Seed 2.0模型）',
        '模型名称：doubao-seed-2.0-lite-260215',
        '输出方式：SSE流式输出（Server-Sent Events）'
    ]
    for t in ai_tech:
        doc.add_paragraph(t, style='List Bullet')
    
    doc.add_paragraph('【选型理由】')
    ai_reasons = [
        '合规性：豆包模型通过国家生成式AI服务备案，符合检察系统合规要求',
        '专业性：针对中文法律场景进行了专项优化，劳动法领域回答准确率高',
        '经济性：Lite版本成本低、响应快，适合高并发法律咨询场景',
        '稳定性：coze-coding-dev-sdk提供企业级SLA保障，接口可用性≥99.9%',
        '流式输出：SSE协议实现打字机效果，提升用户交互体验'
    ]
    for r in ai_reasons:
        doc.add_paragraph(r, style='List Bullet')
    
    add_heading(doc, '2.2 前后端开发技术', 2)
    
    doc.add_paragraph('【前端技术栈】')
    fe_headers = ['技术/工具', '版本', '选型理由']
    fe_rows = [
        ['Next.js', '16.1.1', 'App Router支持服务端渲染SEO优化，React Server Components减少客户端JS体积'],
        ['React', '19.2.3', '最新稳定版本，支持Suspense、Server Actions等新特性'],
        ['TypeScript', '5.x', '类型安全，提升代码质量和可维护性'],
        ['Tailwind CSS', '4', '原子化CSS，开发效率高，产物小'],
        ['shadcn/ui', '-', '基于Radix UI的无障碍组件库，支持暗色模式'],
        ['react-hook-form', '7.70', '高性能表单库，减少重渲染'],
        ['zod', '4.3', 'TypeScript优先的模式声明和验证库']
    ]
    create_table(doc, fe_headers, fe_rows)
    doc.add_paragraph()
    
    doc.add_paragraph('【后端技术栈】')
    be_headers = ['技术/工具', '版本', '选型理由']
    be_rows = [
        ['Next.js API Routes', '16.1.1', '统一的开发体验，API与页面同仓库便于维护'],
        ['Supabase Client', '2.95.3', '提供数据库、认证、存储等BaaS能力，开箱即用'],
        ['AWS S3 SDK', '3.958.0', 'S3兼容对象存储，用于文档和知识库存储'],
        ['xlsx', '0.18.5', 'Excel解析库，用于知识库数据导入处理']
    ]
    create_table(doc, be_headers, be_rows)
    doc.add_paragraph()
    
    add_heading(doc, '2.3 数据库选型', 2)
    
    db_headers = ['数据库类型', '选型产品', '版本', '选型理由']
    db_rows = [
        ['关系型数据库', 'Supabase PostgreSQL', '15+', '支持复杂查询、事务、JSON类型；Supabase提供RESTful和实时订阅API'],
        ['对象存储', 'S3兼容存储', '-', '低成本、高可靠；支持大文件（文书、知识库Excel）；S3 SDK成熟稳定']
    ]
    create_table(doc, db_headers, db_rows)
    doc.add_paragraph()
    
    add_heading(doc, '2.4 关键支撑技术', 2)
    support_tech = [
        'Server-Sent Events（SSE）：实现AI回复流式输出，降低首字节等待时间',
        'React Server Components（RSC）：服务端组件减少客户端JS体积，提升首屏性能',
        'Dynamic Import：非首屏组件动态加载，缩短白屏时间',
        'ReactDOM.preconnect：预连接AI资源域名，优化DNS解析',
        'ResizeObserver：监听输入区域高度变化，动态调整布局'
    ]
    for t in support_tech:
        doc.add_paragraph(t, style='List Bullet')
    
    # ============ 3. 数据架构与数据治理 ============
    add_heading(doc, '3. 数据架构与数据治理（项目核心亮点：多源数据融合）', 1)
    
    add_heading(doc, '3.1 数据来源', 2)
    
    source_headers = ['数据来源', '数据类型', '数据格式', '接入方式']
    source_rows = [
        ['Excel知识库文件', '问答对、案例数据', 'XLSX', '上传至S3，对象存储读取'],
        ['数据库案例库', '案件摘要、裁判结果', 'JSON/SQL', 'Supabase查询接口'],
        ['用户表单数据', '线索信息、申请信息', 'JSON', 'API接口提交'],
        ['AI生成内容', '咨询回复、文书内容', 'Markdown/Text', 'LLM流式生成'],
        ['系统配置', '公告、模板、设置', 'JSON/SQL', 'Supabase管理接口']
    ]
    create_table(doc, source_headers, source_rows)
    doc.add_paragraph()
    
    add_heading(doc, '3.2 数据处理流程', 2)
    
    flow_text = '''
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Excel文件  │───▶│  S3存储    │───▶│  API读取   │───▶│  XLSX解析  │
│ (知识库)    │    │ (对象存储)  │    │             │    │  (xlsx库)  │
└─────────────┘    └─────────────┘    └─────────────┘    └──────┬──────┘
                                                                 │
                                                                 ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  AI服务层   │◀───│  上下文组装 │◀───│  数据融合   │◀───│  问答对    │
│  (LLM调用)  │    │  (Prompt)   │    │             │    │  (文本)    │
└──────┬──────┘    └─────────────┘    └─────────────┘    └─────────────┘
       │
       ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  流式输出   │───▶│  用户界面   │───▶│  咨询记录   │
│  (SSE)      │    │  (打字机)   │    │  (存储)     │
└─────────────┘    └─────────────┘    └─────────────┘
'''
    p = doc.add_paragraph()
    run = p.add_run(flow_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(8)
    
    add_heading(doc, '3.3 数据存储分类', 2)
    
    doc.add_paragraph('【基础业务数据】')
    base_data = [
        'reports（线索数据）：农民工欠薪线索信息，含个人信息、用工信息、欠薪金额等',
        'applications（申请数据）：支持起诉申请、法律援助申请信息',
        'consultations（咨询数据）：AI对话记录，支持会话追踪和数据分析',
        'admins（管理数据）：后台管理员账号和权限信息'
    ]
    for d in base_data:
        doc.add_paragraph(d, style='List Bullet')
    
    doc.add_paragraph('【法律知识库】')
    kb_data = [
        'knowledge_base（知识库）：分类案例、法律条文、维权指南',
        'templates（文书模板）：起诉状、申请书等标准模板',
        'announcements（公告）：平台公告、政策通知',
        'Excel知识库文件：S3存储的问答对源文件，支持热更新'
    ]
    for d in kb_data:
        doc.add_paragraph(d, style='List Bullet')
    
    doc.add_paragraph('【分析数据】')
    analysis_data = [
        'documents（文书数据）：生成的各类法律文书及版本历史',
        'cases（案件库）：已结案件信息，用于参考案例推荐',
        'notifications（通知记录）：系统通知和推送记录',
        'settings（系统设置）：功能开关、阈值配置等'
    ]
    for d in analysis_data:
        doc.add_paragraph(d, style='List Bullet')
    
    add_heading(doc, '3.4 数据互通机制', 2)
    
    interop_headers = ['互通场景', '数据流向', '技术实现']
    interop_rows = [
        ['Excel知识库 → AI咨询', 'S3 → API → LLM', 'S3 SDK读取文件 → xlsx解析 → 拼接到Prompt'],
        ['数据库案例 → 文书生成', 'Supabase → API → LLM', 'Supabase查询 → 过滤相关案例 → Prompt上下文'],
        ['用户表单 → 线索数据', '前端表单 → API → PostgreSQL', 'react-hook-form验证 → POST /api/reports → INSERT'],
        ['AI生成 → 文书存储', 'LLM → API → Supabase/S3', '流式接收 → 完整拼接 → 双写存储'],
        ['咨询记录 → 数据分析', 'AI响应 → API → Supabase', '会话结束后异步保存 → 支持BI分析']
    ]
    create_table(doc, interop_headers, interop_rows)
    doc.add_paragraph()
    
    # ============ 4. 核心功能模块技术实现 ============
    add_heading(doc, '4. 核心功能模块技术实现（对应平台功能，写技术逻辑）', 1)
    
    add_heading(doc, '4.1 线索收集模块', 2)
    
    doc.add_paragraph('【功能描述】')
    doc.add_paragraph('农民工通过引导式表单填报欠薪线索信息，系统自动生成线索编号并存储。')
    
    doc.add_paragraph('【技术流程】')
    report_flow = [
        'Step 1 - 表单渲染：Next.js服务端渲染表单骨架，react-hook-form管理状态',
        'Step 2 - 客户端验证：zod schema验证手机号格式、身份证长度等',
        'Step 3 - 分步引导：单页面多步骤表单，降低信息填写压力',
        'Step 4 - 服务端接收：POST /api/reports 接收JSON数据',
        'Step 5 - 数据入库：PostgreSQL INSERT，生成线索编号 XC+日期+随机数',
        'Step 6 - 结果返回：返回线索ID和编号，前端展示提交成功页面'
    ]
    for f in report_flow:
        doc.add_paragraph(f, style='List Bullet')
    
    doc.add_paragraph('【核心代码】')
    add_code_block(doc, '''
// API路由处理
export async function POST(request: NextRequest) {
  const body = await request.json();
  
  // 手机号格式验证
  if (!/^1[3-9]\\d{9}$/.test(body.phone)) {
    return NextResponse.json({ error: '手机号格式错误' }, { status: 400 });
  }
  
  // 生成线索编号
  const reportNumber = \`XC\${Date.now()}\${Math.random().toString(36).substr(2, 4)}\`;
  
  // 写入数据库
  const result = await client.query(
    \`INSERT INTO reports (..., status) VALUES (...) RETURNING ...\`,
    [..., 'pending']
  );
  
  return NextResponse.json({ success: true, reportNumber });
}
''')
    
    add_heading(doc, '4.2 智能法律咨询模块', 2)
    
    doc.add_paragraph('【功能描述】')
    doc.add_paragraph('基于LLM的7×24小时法律智能咨询，支持多轮对话、流式输出、参考案例推荐。')
    
    doc.add_paragraph('【技术流程】')
    consult_flow = [
        'Step 1 - 用户输入：React状态管理，支持快捷问题点击',
        'Step 2 - SSE发起：fetch + EventSource，AbortController支持中断',
        'Step 3 - 知识库获取：异步下载Excel知识库（1小时缓存）',
        'Step 4 - 案例查询：Supabase查询相关参考案例',
        'Step 5 - Prompt构建：组装系统提示词+知识库+对话历史',
        'Step 6 - LLM调用：coze-coding-dev-sdk流式调用Seed模型',
        'Step 7 - 流式响应：ReadableStream + TextEncoder，SSE推送前端',
        'Step 8 - 打字机渲染：前端逐块接收并追加显示',
        'Step 9 - 会话存储：流结束后异步保存咨询记录'
    ]
    for f in consult_flow:
        doc.add_paragraph(f, style='List Bullet')
    
    doc.add_paragraph('【核心代码】')
    add_code_block(doc, '''
// SSE流式输出核心实现
const stream = client.stream(messages, {
  model: 'doubao-seed-2.0-lite-260215',
  temperature: 0.7,
  streaming: true
});

return new Response(readableStream, {
  headers: {
    'Content-Type': 'text/event-stream',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
  },
});
''')
    
    doc.add_paragraph('【技术亮点】')
    consult_highlights = [
        '流式输出：SSE协议实现首字节快速响应，用户体验接近实时对话',
        '知识库热更新：Excel文件上传至S3后自动生效，无需代码发布',
        '1小时缓存：减少存储IO压力，降低知识库获取延迟',
        '多源融合：Excel问答库 + 数据库案例库 + LLM原生能力三重增强'
    ]
    for h in consult_highlights:
        doc.add_paragraph(h, style='List Bullet')
    
    add_heading(doc, '4.3 民事起诉状一键生成', 2)
    
    doc.add_paragraph('【功能描述】')
    doc.add_paragraph('用户填写案件信息表单，AI自动生成符合法律规范的民事起诉状文书。')
    
    doc.add_paragraph('【技术流程】')
    doc_flow = [
        'Step 1 - 表单收集：原告/被告信息、案由、欠薪金额、时间线等',
        'Step 2 - 证据支持：用户可选填写已有证据清单',
        'Step 3 - 模板选择：根据案由自动匹配合规的文书模板',
        'Step 4 - 案例参考：查询相似案例作为生成上下文',
        'Step 5 - LLM生成：专业法律提示词模板 + 案件信息 → 文书内容',
        'Step 6 - 双写存储：文书内容存入Supabase + S3对象存储',
        'Step 7 - 用户获取：支持在线预览、一键复制、下载Word'
    ]
    for f in doc_flow:
        doc.add_paragraph(f, style='List Bullet')
    
    doc.add_paragraph('【支持的文书类型】')
    doc_types = [
        '民事起诉状：标准的劳动争议民事诉讼文书',
        '支持起诉申请书：申请检察院支持起诉的专用文书',
        '劳动争议申请书：劳动仲裁阶段的申请书'
    ]
    for t in doc_types:
        doc.add_paragraph(t, style='List Bullet')
    
    add_heading(doc, '4.4 支持起诉模块', 2)
    
    doc.add_paragraph('【功能描述】')
    doc.add_paragraph('农民工在线提交检察支持起诉申请，平台审核后移交检察机关处理。')
    
    doc.add_paragraph('【技术流程】')
    apply_flow = [
        'Step 1 - 申请表单：个人信息、用工单位、欠薪情况、法律援助需求',
        'Step 2 - 材料上传：支持上传证据材料（图片、PDF）至S3',
        'Step 3 - 智能预审：AI自动检查材料完整性和合规性',
        'Step 4 - 申请提交：POST /api/apply，写入applications表',
        'Step 5 - 后台审核：管理员在Dashboard审核申请材料',
        'Step 6 - 案件流转：审核通过后创建案件记录，进入案件库',
        'Step 7 - 结果通知：短信/站内通知申请人审核结果'
    ]
    for f in apply_flow:
        doc.add_paragraph(f, style='List Bullet')
    
    add_heading(doc, '4.5 辅助功能模块', 2)
    
    doc.add_paragraph('【公告轮播】')
    doc.add_paragraph('顶部滚动公告栏，展示最新政策通知和平台公告，支持图片Banner。')
    
    doc.add_paragraph('【快捷入口】')
    doc.add_paragraph('首页快捷按钮：线索填报、智能咨询、文书生成、申请支持起诉。')
    
    doc.add_paragraph('【隐私协议弹窗】')
    doc.add_paragraph('首次访问弹窗告知隐私政策，用户同意后记录Cookie，避免重复弹窗。')
    
    # ============ 5. 安全技术架构 ============
    add_heading(doc, '5. 安全技术架构（检察项目必写：合规+数据安全）', 1)
    
    add_heading(doc, '5.1 数据安全', 2)
    data_sec = [
        '数据分类分级：敏感数据（身份证号、手机号）加密存储，公开数据（公告）无加密',
        '传输加密：全站HTTPS，TLS 1.3协议，防止中间人攻击',
        '密钥管理：Supabase密钥通过环境变量注入，不硬编码在代码中',
        '备份机制：Supabase托管自动备份，支持时间点恢复（PITR）',
        '数据脱敏：后台管理界面展示身份证/手机号时进行掩码处理'
    ]
    for s in data_sec:
        doc.add_paragraph(s, style='List Bullet')
    
    add_heading(doc, '5.2 应用安全', 2)
    app_sec = [
        '输入验证：客户端zod验证 + 服务端二次校验，防止XSS和SQL注入',
        '认证授权：Session-based认证，密码bcrypt哈希存储，防止彩虹表攻击',
        'CSRF防护：SameSite Cookie策略，阻止跨站请求伪造',
        '速率限制：API接口限流，防止暴力破解和DDoS攻击',
        'Hydration安全：SSR/CSR一致性保证，避免恶意内容注入'
    ]
    for s in app_sec:
        doc.add_paragraph(s, style='List Bullet')
    
    add_heading(doc, '5.3 网络安全', 2)
    net_sec = [
        'WAF防护：Coze Platform Gateway提供Web应用防火墙',
        'DDoS防护：平台级流量清洗，异常IP自动封禁',
        '网络隔离：生产环境与开发环境网络隔离',
        '端口收敛：仅开放5000 HTTP端口，最小化攻击面'
    ]
    for s in net_sec:
        doc.add_paragraph(s, style='List Bullet')
    
    add_heading(doc, '5.4 合规安全', 2)
    compliance = [
        '个人信息保护：遵循《个人信息保护法》，用户同意后才收集数据',
        '数据留存：咨询记录留存期限符合法规要求，到期自动清理',
        '审计日志：关键操作（登录、审核、删除）记录详细日志',
        'AI合规：使用通过备案的大模型服务，输出内容符合法律法规',
        '应急预案：制定数据泄露应急响应预案，定期演练'
    ]
    for c in compliance:
        doc.add_paragraph(c, style='List Bullet')
    
    # ============ 6. 性能与可扩展性设计 ============
    add_heading(doc, '6. 性能与可扩展性设计（适配大规模使用）', 1)
    
    add_heading(doc, '6.1 性能指标', 2)
    perf_headers = ['指标名称', '目标值', '优化措施']
    perf_rows = [
        ['首屏加载时间(FCP)', '< 1.5s', 'SSR服务端渲染，关键CSS内联，首屏资源preload'],
        ['首字节时间(TTFB)', '< 200ms', 'CDN加速，服务器端缓存'],
        ['交互就绪时间(INP)', '< 200ms', '减少主线程阻塞，代码分割'],
        ['LCP指标', '< 2.5s', '首屏大图fetchpriority=high，禁止懒加载'],
        ['AI咨询响应时间', '首字节< 500ms', 'SSE流式输出，预热LLM连接'],
        ['文书生成时间', '< 3s', '流式生成，大文档分块处理'],
        ['系统可用性', '≥ 99.5%', '多节点冗余部署，自动故障转移']
    ]
    create_table(doc, perf_headers, perf_rows)
    doc.add_paragraph()
    
    add_heading(doc, '6.2 兼容性设计', 2)
    compat = [
        '移动端优先：响应式布局，适配320px-1920px屏幕宽度',
        '低版本浏览器兼容：支持Chrome/Firefox/Safari/Edge最近2个版本',
        '无障碍支持：遵循WCAG 2.1 AA标准，shadcn/ui组件内置无障碍支持',
        '暗色模式：支持系统级暗色模式切换',
        '触摸优化：移动端按钮最小点击区域48×48px'
    ]
    for c in compat:
        doc.add_paragraph(c, style='List Bullet')
    
    add_heading(doc, '6.3 横向扩展', 2)
    h_scale = [
        '无状态设计：Next.js应用层无状态，便于水平扩展',
        '负载均衡：Coze平台Gateway自动负载分发',
        '数据库连接池：PostgreSQL连接池管理，高并发下复用连接',
        'API限流：基于令牌桶算法的接口限流，保护后端资源',
        '知识库缓存：Excel知识库1小时缓存，减少存储压力'
    ]
    for s in h_scale:
        doc.add_paragraph(s, style='List Bullet')
    
    add_heading(doc, '6.4 纵向升级', 2)
    v_upgrade = [
        'Next.js升级：遵循升级指南平滑升级，不破坏现有功能',
        'React版本升级：支持React 18→19平滑升级，RSC向后兼容',
        'AI模型升级：coze-coding-dev-sdk封装底层模型，API兼容',
        '数据库升级：Supabase托管自动小版本升级，大版本提前通知'
    ]
    for u in v_upgrade:
        doc.add_paragraph(u, style='List Bullet')
    
    # ============ 7. 技术创新性分析 ============
    add_heading(doc, '7. 技术创新性分析（匹配1.6创新点）', 1)
    
    add_heading(doc, '7.1 多源数据融合 + AI智能应答一体化', 2)
    innovation1 = '''技术创新点：
• 创新性实现Excel知识库 + 数据库案例库 + LLM原生能力的三角融合架构
• Excel知识库作为可热更新的知识源，管理员可随时上传更新问答对，无需代码发布
• 每次AI咨询请求自动获取最新知识库，确保回答的时效性和准确性
• 通过S3对象存储 + xlsx解析实现知识库的松耦合集成

应用价值：
• 解决了传统法律咨询系统知识更新慢的问题
• 降低了运维成本，非技术人员可自主管理知识库
• 提升了AI回答的专业度和可信度'''
    doc.add_paragraph(innovation1)
    
    add_heading(doc, '7.2 法律垂类大模型轻量化落地（低成本、高可用）', 2)
    innovation2 = '''技术创新点：
• 采用豆包Seed Lite模型（doubao-seed-2.0-lite-260215），相比标准模型成本降低60%
• 流式输出（SSE）减少用户等待感知时间，提升交互体验
• 1小时缓存策略减少重复调用，降低token消耗
• 模型fine-tuning-free，直接通过Prompt工程实现法律场景适配

应用价值：
• 大幅降低AI服务运营成本，适合公益类项目预算限制
• 高可用性保障（≥99.9% SLA），确保服务稳定
• 快速部署上线，无需漫长的模型训练周期'''
    doc.add_paragraph(innovation2)
    
    add_heading(doc, '7.3 农民工低门槛技术路径（语音/引导式/极简操作）', 2)
    innovation3 = '''技术创新点：
• 分步引导式表单设计：将复杂信息拆解为多个简单步骤，每步仅需填写3-5个字段
• 智能提示与自动补全：表单字段提供示例提示，减少用户输入负担
• React Hook Form + Zod：实时表单验证，错误信息友好展示
• 快捷问题按钮：智能咨询页面预设6个高频问题，点击即可咨询
• 响应式移动端适配：农民工主要通过手机访问，UI针对移动端优化

应用价值：
• 真正实现"让农民工会用、愿意用"的设计目标
• 降低数字鸿沟影响，保障弱势群体平等获得法律服务
• 提升线索填报完整度和准确度'''
    doc.add_paragraph(innovation3)
    
    add_heading(doc, '7.4 数字检察+社会治理的技术闭环', 2)
    innovation4 = '''技术创新点：
• 构建"线索填报 → 智能咨询 → 文书生成 → 支持起诉 → 案件管理"全流程闭环
• 线索数据自动汇聚至检察机关，便于统计分析欠薪趋势和热点地区
• 支持起诉申请一键转交，缩短检察机关案件获取时间
• 案件库数据反哺AI知识库，形成"办案-学习-优化"的良性循环

应用价值：
• 实现检察职能与信息化手段深度融合
• 提升检察机关服务民生领域的工作效能
• 为社会治理提供数据支撑和决策参考'''
    doc.add_paragraph(innovation4)
    
    # ============ 8. 技术风险与应对措施 ============
    add_heading(doc, '8. 技术风险与应对措施（匹配1.5风险分析）', 1)
    
    add_heading(doc, '8.1 系统稳定性风险', 2)
    stability_risk = [
        '风险描述：LLM服务不可用或响应超时，导致智能咨询功能瘫痪',
        '风险等级：中高',
        '应对措施：',
        '  • 熔断机制：LLM调用添加超时限制（30s），超时时返回友好提示',
        '  • 降级策略：服务不可用时显示"当前咨询繁忙，请稍后再试"',
        '  • 多模型备份：预留备选模型通道，主模型故障时自动切换',
        '  • 监控告警：关键指标（错误率、响应时间）设置阈值告警'
    ]
    for r in stability_risk:
        doc.add_paragraph(r, style='List Bullet' if r.startswith('  •') else None)
    
    add_heading(doc, '8.2 AI模型风险', 2)
    model_risk = [
        '风险描述：AI生成的回答存在法律错误，可能误导用户',
        '风险等级：中',
        '应对措施：',
        '  • 提示免责：AI回答明确标注"仅供参考，建议咨询专业律师"',
        '  • 知识库约束：Prompt工程限制回答范围在知识库覆盖领域内',
        '  • 案例验证：生成法律文书时必须引用具体法律条文',
        '  • 人工审核：关键文书（支持起诉申请书）后台人工复核',
        '  • 反馈机制：用户可对AI回答进行评价，持续优化模型'
    ]
    for r in model_risk:
        doc.add_paragraph(r, style='List Bullet' if r.startswith('  •') else None)
    
    add_heading(doc, '8.3 数据对接风险', 2)
    data_risk = [
        '风险描述：知识库Excel文件格式错误或S3读取失败',
        '风险等级：低',
        '应对措施：',
        '  • 文件校验：上传时校验Excel格式，格式错误拒绝接收',
        '  • 异常捕获：S3读取和xlsx解析添加try-catch，异常时使用缓存',
        '  • 缓存保护：缓存失效时不删除旧缓存，确保服务连续性',
        '  • 告警通知：知识库加载失败时发送告警通知管理员'
    ]
    for r in data_risk:
        doc.add_paragraph(r, style='List Bullet' if r.startswith('  •') else None)
    
    add_heading(doc, '8.4 安全风险', 2)
    security_risk = [
        '风险描述：恶意用户通过接口注入攻击或爬取数据',
        '风险等级：中',
        '应对措施：',
        '  • 输入过滤：所有用户输入进行XSS过滤和SQL参数化',
        '  • 频率限制：同一IP/用户单位时间内请求次数限制',
        '  • 认证隔离：管理后台与公开API使用不同认证策略',
        '  • 日志审计：记录所有管理操作，支持事后追溯',
        '  • 渗透测试：上线前进行安全扫描和渗透测试'
    ]
    for r in security_risk:
        doc.add_paragraph(r, style='List Bullet' if r.startswith('  •') else None)
    
    # ============ 附录 ============
    add_heading(doc, '附录：核心技术参数汇总', 1)
    
    appendix_headers = ['参数类别', '配置项', '当前值']
    appendix_rows = [
        ['AI服务', 'LLM模型', 'doubao-seed-2.0-lite-260215'],
        ['AI服务', 'Temperature', '0.7'],
        ['AI服务', '知识库缓存', '1小时'],
        ['数据库', 'Supabase', 'PostgreSQL 15+'],
        ['数据库', '连接超时', '30秒'],
        ['存储', 'S3兼容存储', '已集成'],
        ['前端', 'Next.js', '16.1.1'],
        ['前端', 'React', '19.2.3'],
        ['前端', 'SSR/CSR', '双端渲染'],
        ['部署', '服务端口', '5000'],
        ['部署', 'Node.js', '24+']
    ]
    create_table(doc, appendix_headers, appendix_rows)
    
    # 保存文档
    output_path = '/workspace/projects/assets/第四部分 技术架构与分析_完整版.docx'
    doc.save(output_path)
    print(f'文档已生成: {output_path}')

if __name__ == '__main__':
    main()
