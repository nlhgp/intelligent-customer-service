# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    # 创建演示文稿
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 定义颜色主题
    primary_color = RGBColor(41, 128, 185)  # 蓝色
    secondary_color = RGBColor(231, 76, 60)  # 红色
    text_color = RGBColor(44, 62, 80)  # 深灰
    white_color = RGBColor(255, 255, 255)

    # 幻灯片1: 封面
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "宿州市企业客服大模型(RAG+Agent)"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = primary_color
    p.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(11.333), Inches(1))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = "项目章程"
    p.font.size = Pt(28)
    p.font.color.rgb = text_color
    p.alignment = PP_ALIGN.CENTER

    info_box = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(11.333), Inches(1.5))
    tf = info_box.text_frame
    p = tf.paragraphs[0]
    p.text = "项目编号: SZ-CSLLM-2024-001  |  版本: V1.0  |  编制日期: 2026年3月26日"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color
    p.alignment = PP_ALIGN.CENTER

    # 幻灯片2: 项目概况
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目概况"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "项目目标"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = primary_color

    p = tf.add_paragraph()
    p.text = "构建基于RAG（检索增强生成）和Agent技术的企业智能客服大模型系统，为宿州市预制菜、物流、家电、机械制造等行业企业提供自动化客户服务解决方案。"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color
    p.level = 0

    p = tf.add_paragraph()
    p.text = "\n项目愿景"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = primary_color

    p = tf.add_paragraph()
    p.text = "成为宿州市企业数字化转型的标杆项目，降低企业运营成本，提升客户服务体验，推动区域经济发展。"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color
    p.level = 0

    # 幻灯片3: 项目背景与必要性
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目背景与必要性"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "背景"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    p = tf.add_paragraph()
    p.text = "• 宿州市企业面临客服成本高、响应慢、服务质量不稳定等问题"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 传统人工客服无法7×24小时在线服务"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 客户咨询量增长，人力成本压力增大"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• AI大模型技术成熟，为企业智能化转型提供机遇"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n市场需求"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    p = tf.add_paragraph()
    p.text = "• 降低企业客服成本30%-50%"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 提升客户满意度至90%以上"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 实现7×24小时智能响应"
    p.font.size = Pt(16)
    p.font.color.rgb = text_color

    # 幻灯片4: 适用行业
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "适用行业"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    industries = [
        ("1. 预制菜企业", ["产品咨询（配方、营养、保存方法）", "订单查询与修改", "配送进度跟踪", "售后投诉处理"]),
        ("2. 物流企业", ["运单查询与跟踪", "价格咨询与计算", "投诉与理赔处理", "服务网点查询"]),
        ("3. 家电企业", ["产品功能介绍", "安装预约服务", "故障诊断与维修", "保修政策咨询"]),
        ("4. 机械制造企业", ["技术参数查询", "定制需求对接", "售后技术支持", "备件采购咨询"])
    ]

    for industry, services in industries:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = industry
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for service in services:
            p = tf.add_paragraph()
            p.text = f"  • {service}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片5: 项目核心功能
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目核心功能"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    features = [
        ("1. 自动回复客户咨询", ["智能意图识别", "多轮对话管理", "上下文理解", "自然语言生成"]),
        ("2. 处理订单查询", ["订单状态查询", "物流信息跟踪", "订单修改/取消", "历史订单回顾"]),
        ("3. 售后服务", ["投诉工单创建", "问题分类与路由", "处理进度跟踪", "满意度评价"]),
        ("4. 产品推荐", ["基于用户画像推荐", "协同过滤推荐", "场景化推荐", "交叉销售与追加销售"])
    ]

    for feature, details in features:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = feature
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for detail in details:
            p = tf.add_paragraph()
            p.text = f"  • {detail}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片6: 项目价值
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目价值"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "直接价值"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = primary_color

    p = tf.add_paragraph()
    p.text = "• 成本降低：减少人工客服30%-50%，降低人力成本"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 效率提升：响应时间从平均5分钟缩短至30秒内"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 服务提升：7×24小时不间断服务，客户满意度提升至90%+"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n间接价值"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    p = tf.add_paragraph()
    p.text = "• 数据积累：收集客户对话数据，为产品优化提供洞察"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 品牌形象：树立科技化、智能化企业形象"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "• 竞争力：提升企业在市场中的差异化竞争优势"
    p.font.size = Pt(18)
    p.font.color.rgb = text_color

    # 幻灯片7: 项目范围
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目范围"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "包含范围"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    in_scope = [
        "智能客服对话系统开发",
        "RAG知识库系统建设",
        "Agent智能引擎开发",
        "多行业知识库内容建设",
        "企业API接口开发",
        "前端用户界面开发",
        "系统部署与上线",
        "用户培训与技术支持"
    ]

    for item in in_scope:
        p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n不包含范围"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    out_scope = [
        "企业内部业务系统改造",
        "硬件设备采购",
        "第三方系统深度集成（超出API范围）",
        "长期运维服务（仅提供1年质保）"
    ]

    for item in out_scope:
        p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    # 幻灯片8: 项目干系人
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目干系人"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    stakeholders = [
        ("项目发起人", ["宿州市工业和信息化局", "宿州市商务局"]),
        ("项目负责人", ["项目经理：负责整体项目协调与推进"]),
        ("项目团队", [
            "技术总监：负责技术架构与实现",
            "AI算法工程师：负责RAG和Agent开发",
            "全栈开发工程师：负责前后端开发",
            "产品经理：负责需求分析与产品设计",
            "测试工程师：负责系统测试与质量保障"
        ]),
        ("客户方干系人", ["试点企业代表：提供需求反馈与验收", "最终用户：系统使用者"])
    ]

    for role, members in stakeholders:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = role
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for member in members:
            p = tf.add_paragraph()
            p.text = f"  • {member}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片9: 项目里程碑
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目里程碑"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    milestones = [
        ("第一阶段：需求分析与设计（2周）", [
            "业务需求调研",
            "技术方案设计",
            "系统架构设计",
            "原型设计"
        ]),
        ("第二阶段：核心功能开发（8周）", [
            "RAG系统开发",
            "Agent引擎开发",
            "对话服务开发",
            "知识库建设"
        ]),
        ("第三阶段：业务集成与测试（4周）", [
            "企业API对接",
            "系统集成测试",
            "性能优化",
            "安全测试"
        ]),
        ("第四阶段：试点上线（2周）", [
            "试点企业部署",
            "用户培训",
            "试运行",
            "问题修复"
        ]),
        ("第五阶段：验收与交付（1周）", [
            "项目验收",
            "文档交付",
            "知识转移",
            "正式上线"
        ])
    ]

    for milestone, tasks in milestones:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = milestone
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for task in tasks:
            p = tf.add_paragraph()
            p.text = f"  • {task}"
            p.font.size = Pt(14)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片10: 技术架构
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "技术架构"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "总体架构"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    layers = [
        "• 前端层：React/Vue Web应用",
        "• API网关层：Kong/Nginx网关",
        "• 应用服务层：FastAPI微服务架构",
        "• Agent智能层：意图识别、任务编排、工具调用",
        "• RAG检索层：ChromaDB向量数据库、知识库管理",
        "• 大模型层：支持OpenAI、通义千问、ChatGLM等",
        "• 数据层：MySQL、Redis、MinIO"
    ]

    for layer in layers:
        p = tf.add_paragraph()
        p.text = layer
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n核心技术"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    techs = ["LLM大语言模型", "RAG检索增强生成", "Agent智能代理", "向量数据库", "微服务架构"]
    for tech in techs:
        p = tf.add_paragraph()
        p.text = f"• {tech}"
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    # 幻灯片11: 技术选型
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "技术选型"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    tech_stack = [
        ("大模型", ["OpenAI GPT-4（主要）", "通义千问Qwen（备选）", "ChatGLM（备选）"]),
        ("向量数据库", ["ChromaDB（开源，易部署）", "Milvus（企业级，高性能）"]),
        ("后端框架", ["FastAPI（Python）", "Spring Boot（Java，可选）"]),
        ("前端框架", ["React 18", "Ant Design"]),
        ("部署架构", ["Docker + Kubernetes", "Nginx负载均衡", "Prometheus + Grafana监控"])
    ]

    for category, items in tech_stack:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片12: 项目预算
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目预算"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    budgets = [
        ("人力成本（120万元）", [
            "项目经理：15万元",
            "技术总监：20万元",
            "AI算法工程师×2：40万元",
            "全栈开发工程师×2：30万元",
            "产品经理：10万元",
            "测试工程师：5万元"
        ]),
        ("基础设施成本（30万元）", [
            "云服务器：15万元/年",
            "数据库服务：8万元/年",
            "对象存储：5万元/年",
            "网络带宽：2万元/年"
        ]),
        ("第三方服务成本（20万元）", [
            "LLM API调用：15万元/年",
            "短信/邮件服务：3万元/年",
            "监控告警服务：2万元/年"
        ]),
        ("其他成本（10万元）", [
            "软件授权：5万元",
            "培训费用：3万元",
            "差旅费用：2万元"
        ])
    ]

    for category, items in budgets:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(14)
            p.font.color.rgb = text_color
            p.level = 1

    p = tf.add_paragraph()
    p.text = "\n项目总预算：180万元"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    # 幻灯片13: 项目风险与应对
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目风险与应对"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    risks = [
        ("技术风险", [
            "风险：LLM生成内容不准确或幻觉",
            "应对：RAG技术结合知识库，建立内容审核机制",
            "风险：响应延迟影响用户体验",
            "应对：优化检索算法，引入缓存机制，模型量化"
        ]),
        ("业务风险", [
            "风险：企业客户接受度不高",
            "应对：加强前期沟通，提供试点体验，逐步推广",
            "风险：知识库内容不足",
            "应对：建立知识库持续更新机制，引入人工审核"
        ]),
        ("资源风险", [
            "风险：项目延期",
            "应对：采用敏捷开发方法，定期评估进度，及时调整",
            "风险：预算超支",
            "应对：严格控制成本，优先保证核心功能，非必要功能延后"
        ])
    ]

    for category, items in risks:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(14)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片14: 项目成功标准
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目成功标准"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "定量指标"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    quantitative = [
        "• 系统响应时间 < 3秒",
        "• 问题解决率 > 85%",
        "• 客户满意度 > 90%",
        "• 人工客服工作量减少 > 30%",
        "• 系统可用性 > 99.5%"
    ]

    for item in quantitative:
        p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(17)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n定性指标"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    qualitative = [
        "• 试点企业反馈良好",
        "• 系统稳定运行",
        "• 知识库内容准确完善",
        "• 用户界面友好易用",
        "• 文档齐全完整"
    ]

    for item in qualitative:
        p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(17)
        p.font.color.rgb = text_color

    # 幻灯片15: 项目交付物
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目交付物"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    deliverables = [
        ("软件交付物", [
            "智能客服系统源代码",
            "Docker镜像和部署脚本",
            "数据库脚本和初始数据",
            "API接口文档"
        ]),
        ("文档交付物", [
            "需求规格说明书",
            "系统设计文档",
            "数据库设计文档",
            "API接口文档",
            "用户操作手册",
            "系统运维手册",
            "测试报告"
        ]),
        ("培训交付物", [
            "管理员培训",
            "终端用户培训",
            "技术文档",
            "视频教程"
        ])
    ]

    for category, items in deliverables:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片16: 项目沟通计划
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目沟通计划"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    communications = [
        ("内部沟通", [
            "每日站会：15分钟，同步当天进度与问题",
            "周例会：每周五下午，总结本周工作，规划下周任务",
            "技术评审会：关键技术决策时召开",
            "里程碑评审会：每个阶段结束时召开"
        ]),
        ("外部沟通", [
            "月度汇报：向项目发起人汇报项目进展",
            "需求评审会：与客户方确认需求",
            "用户测试会：邀请试点企业参与测试",
            "验收会议：项目交付时召开"
        ]),
        ("沟通渠道", [
            "企业微信工作群",
            "项目管理平台（Jira/Trello）",
            "邮件通知",
            "视频会议"
        ])
    ]

    for category, items in communications:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(14)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片17: 项目质量保证
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目质量保证"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "质量标准"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    standards = [
        "• 符合GB/T 25000.51软件产品质量要求",
        "• 通过ISO 27001信息安全认证",
        "• 符合《个人信息保护法》和《数据安全法》要求"
    ]

    for standard in standards:
        p = tf.add_paragraph()
        p.text = standard
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n质量措施"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    measures = [
        "• 代码审查机制",
        "• 单元测试覆盖率 > 80%",
        "• 集成测试和端到端测试",
        "• 性能测试和压力测试",
        "• 安全测试和渗透测试",
        "• 用户验收测试（UAT）"
    ]

    for measure in measures:
        p = tf.add_paragraph()
        p.text = measure
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    # 幻灯片18: 项目安全管理
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目安全管理"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    securities = [
        ("数据安全", [
            "数据传输加密（TLS 1.3）",
            "数据存储加密（AES-256）",
            "敏感信息脱敏处理",
            "数据备份与恢复机制"
        ]),
        ("访问安全", [
            "基于角色的访问控制（RBAC）",
            "双因素认证（2FA）",
            "API接口鉴权",
            "操作日志审计"
        ]),
        ("隐私保护", [
            "符合个人信息保护法规",
            "用户数据匿名化处理",
            "数据最小化原则",
            "用户知情同意机制"
        ])
    ]

    for category, items in securities:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片19: 项目后续规划
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目后续规划"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    plans = [
        ("短期规划（3-6个月）", [
            "收集用户反馈，优化系统功能",
            "扩充知识库内容",
            "增加支持的企业数量",
            "提升系统性能和稳定性"
        ]),
        ("中期规划（6-12个月）", [
            "开发移动端应用",
            "增加语音交互功能",
            "集成更多第三方系统",
            "提供数据分析与洞察功能"
        ]),
        ("长期规划（1-3年）", [
            "构建行业知识图谱",
            "开发智能决策支持系统",
            "拓展至其他城市和行业",
            "建设AI客服SaaS平台"
        ])
    ]

    for category, items in plans:
        p = tf.paragraphs[0] if tf.paragraphs[0].text == "" else tf.add_paragraph()
        p.text = category
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = primary_color

        for item in items:
            p = tf.add_paragraph()
            p.text = f"  • {item}"
            p.font.size = Pt(15)
            p.font.color.rgb = text_color
            p.level = 1

    # 幻灯片20: 项目团队介绍
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目团队介绍"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "核心团队"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    team = [
        "• 项目经理：10年项目管理经验，PMP认证",
        "• 技术总监：15年软件开发经验，架构设计专家",
        "• AI算法工程师：5年NLP和大模型开发经验",
        "• 全栈工程师：8年Web应用开发经验",
        "• 产品经理：7年B端产品设计经验",
        "• 测试工程师：6年软件测试经验"
    ]

    for member in team:
        p = tf.add_paragraph()
        p.text = member
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n外部支持"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    support = [
        "• 技术顾问：高校AI领域专家",
        "• 行业专家：各行业资深人士",
        "• 合作伙伴：云服务提供商、LLM服务商"
    ]

    for item in support:
        p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(16)
        p.font.color.rgb = text_color

    # 幻灯片21: 项目审批
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "项目审批"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "审批流程"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    process = [
        "1. 项目章程评审",
        "2. 技术方案评审",
        "3. 预算审批",
        "4. 项目启动"
    ]

    for step in process:
        p = tf.add_paragraph()
        p.text = step
        p.font.size = Pt(17)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n审批人"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    approvers = [
        "• 项目发起人：宿州市工业和信息化局",
        "• 财务审批：宿州市财政局",
        "• 技术审批：宿州市大数据管理局"
    ]

    for approver in approvers:
        p = tf.add_paragraph()
        p.text = approver
        p.font.size = Pt(17)
        p.font.color.rgb = text_color

    # 幻灯片22: 附录
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "附录"
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = "术语表"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = primary_color

    terms = [
        "• RAG：Retrieval-Augmented Generation，检索增强生成",
        "• Agent：智能代理，能够自主执行任务的AI系统",
        "• LLM：Large Language Model，大语言模型",
        "• Prompt：提示词，引导大模型生成的文本",
        "• Embedding：向量化，将文本转换为数值向量"
    ]

    for term in terms:
        p = tf.add_paragraph()
        p.text = term
        p.font.size = Pt(15)
        p.font.color.rgb = text_color

    p = tf.add_paragraph()
    p.text = "\n参考文档"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = secondary_color

    docs = [
        "• 《企业数字化转型指南》",
        "• 《智能客服系统设计规范》",
        "• 《人工智能应用伦理指南》",
        "• 《网络安全等级保护基本要求》"
    ]

    for doc in docs:
        p = tf.add_paragraph()
        p.text = doc
        p.font.size = Pt(15)
        p.font.color.rgb = text_color

    # 幻灯片23: 致谢
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "致谢"
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = primary_color
    p.alignment = PP_ALIGN.CENTER

    content_box = slide.shapes.add_textbox(Inches(2), Inches(3.5), Inches(9.333), Inches(2.5))
    tf = content_box.text_frame
    p = tf.paragraphs[0]
    p.text = "感谢以下单位对本项目的支持："
    p.font.size = Pt(20)
    p.font.color.rgb = text_color
    p.alignment = PP_ALIGN.CENTER

    thanks = [
        "宿州市工业和信息化局",
        "宿州市商务局",
        "宿州市大数据管理局",
        "各试点企业",
        "技术合作伙伴"
    ]

    for thank in thanks:
        p = tf.add_paragraph()
        p.text = thank
        p.font.size = Pt(18)
        p.font.color.rgb = text_color
        p.alignment = PP_ALIGN.CENTER

    slogan_box = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(11.333), Inches(0.8))
    tf = slogan_box.text_frame
    p = tf.paragraphs[0]
    p.text = "让我们携手共建智能化的企业服务生态！"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = secondary_color
    p.alignment = PP_ALIGN.CENTER

    # 幻灯片24: Q&A
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.333), Inches(2))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Q & A"
    p.font.size = Pt(72)
    p.font.bold = True
    p.font.color.rgb = primary_color
    p.alignment = PP_ALIGN.CENTER

    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(11.333), Inches(1.5))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = "提问与交流环节"
    p.font.size = Pt(28)
    p.font.color.rgb = text_color
    p.alignment = PP_ALIGN.CENTER

    p = tf.add_paragraph()
    p.text = "欢迎各位领导、专家提出宝贵意见和建议！"
    p.font.size = Pt(20)
    p.font.color.rgb = text_color
    p.alignment = PP_ALIGN.CENTER

    # 保存演示文稿
    prs.save('项目章程.pptx')
    print("PPT生成成功！文件名：项目章程.pptx")

if __name__ == "__main__":
    create_presentation()