#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文旅智能管理模型 - PPT 生成脚本
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from datetime import datetime

# 创建 PPT
prs = Presentation()

# 设置幻灯片尺寸（16:9）
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def add_title_slide(prs, title, subtitle):
    """添加标题页"""
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle
    return slide

def add_content_slide(prs, title, content_points):
    """添加内容页"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    
    # 添加内容
    tf = slide.placeholders[1].text_frame
    tf.clear()
    
    for point in content_points:
        p = tf.add_paragraph()
        p.text = point
        p.level = 0
        p.font.size = Pt(18)
    
    return slide

def add_two_column_slide(prs, title, left_content, right_content):
    """添加双栏内容页"""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    
    # 左栏
    leftbox = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(6), Inches(5))
    tf = leftbox.text_frame
    for point in left_content:
        p = tf.add_paragraph()
        p.text = point
        p.font.size = Pt(16)
    
    # 右栏
    rightbox = slide.shapes.add_textbox(Inches(7), Inches(2), Inches(6), Inches(5))
    tf = rightbox.text_frame
    for point in right_content:
        p = tf.add_paragraph()
        p.text = point
        p.font.size = Pt(16)
    
    return slide

# ========== 幻灯片 1：封面 ==========
slide = add_title_slide(
    prs,
    "🏛️ 文旅智能管理模型",
    "自动生成组织架构 · 岗位职责 · 人员编制 · ISO 标准 SOP 文档\n\n版本 v1.2 | 2026-04-15"
)

# ========== 幻灯片 2：产品简介 ==========
slide = add_content_slide(
    prs,
    "📖 产品简介",
    [
        "文旅智能管理模型是一款智能化文旅项目管理系统",
        "",
        "🎯 核心价值：",
        "  • 节省时间：从数周缩短到几分钟",
        "  • 标准化：符合 ISO 9001 质量管理体系标准",
        "  • 智能化：AI 自动生成，减少人工错误",
        "  • 可定制：支持 5 大业态、4 种规模",
        "",
        "💡 适用对象：景区/酒店/旅行社/文化场馆/文旅综合体"
    ]
)

# ========== 幻灯片 3：核心功能概览 ==========
slide = add_content_slide(
    prs,
    "🚀 四大核心功能",
    [
        "1️⃣ 智能组织架构生成",
        "   根据业态和规模自动生成管理架构",
        "",
        "2️⃣ 岗位职责自动生成",
        "   含任职要求和 KPI 指标",
        "",
        "3️⃣ 人员编制自动计算",
        "   考虑轮休/缺勤/储备，估算人力成本",
        "",
        "4️⃣ ISO 标准 SOP 文档",
        "   符合 ISO 9001 标准的服务流程文档"
    ]
)

# ========== 幻灯片 4：支持的业态 ==========
slide = add_two_column_slide(
    prs,
    "🏢 支持的业态类型",
    [
        "🏞️ 旅游景区",
        "  • 自然公园",
        "  • 主题乐园",
        "  • 历史遗迹",
        "  • 文化村落",
        "",
        "🏨 酒店住宿",
        "  • 豪华酒店",
        "  • 精品酒店",
        "  • 度假村",
        "  • 青年旅舍"
    ],
    [
        "🧳 旅行社",
        "  • 国内旅行社",
        "  • 出境旅行社",
        "  • 专业旅行社",
        "",
        "🏛️ 文化场馆",
        "  • 博物馆",
        "  • 美术馆",
        "  • 剧院",
        "  • 图书馆",
        "",
        "🏢 文旅综合体"
    ]
)

# ========== 幻灯片 5：支持的规模 ==========
slide = add_content_slide(
    prs,
    "📏 支持的项目规模",
    [
        "🟢 小型：年游客量 0-50 万 | 员工规模 10-50 人",
        "",
        "🔵 中型：年游客量 50-200 万 | 员工规模 50-200 人",
        "",
        "🟠 大型：年游客量 200-500 万 | 员工规模 200-500 人",
        "",
        "🔴 超大型：年游客量 500 万 + | 员工规模 500+ 人"
    ]
)

# ========== 幻灯片 6：功能 1 - 组织架构 ==========
slide = add_content_slide(
    prs,
    "1️⃣ 智能组织架构生成",
    [
        "📋 输入：业态类型 + 项目规模",
        "",
        "📤 输出：完整的管理组织架构",
        "",
        "示例（中型主题乐园）：",
        "  ├── 总经理办公室",
        "  ├── 运营管理部（游客服务/票务/设施）",
        "  ├── 安全保卫部",
        "  ├── 人力资源部",
        "  ├── 财务部",
        "  └── 市场营销部"
    ]
)

# ========== 幻灯片 7：功能 2 - 岗位职责 ==========
slide = add_content_slide(
    prs,
    "2️⃣ 岗位职责自动生成",
    [
        "📋 基于组织架构自动生成",
        "",
        "📤 包含内容：",
        "  • 岗位名称 + 直属上级",
        "  • 岗位职责（详细列表）",
        "  • 任职要求（学历/经验/技能）",
        "  • KPI 指标（量化考核标准）",
        "",
        "示例：游客服务部经理",
        "  - 游客满意度 ≥ 90%",
        "  - 投诉处理及时率 100%"
    ]
)

# ========== 幻灯片 8：功能 3 - 人员编制 ==========
slide = add_content_slide(
    prs,
    "3️⃣ 人员编制自动计算",
    [
        "📋 智能计算因素：",
        "  • 班次轮休系数（1.3-1.5）",
        "  • 缺勤替补系数（1.1-1.2）",
        "  • 关键岗位储备（+10-20%）",
        "  • 人力成本估算",
        "",
        "📤 输出：",
        "  • 编制总数",
        "  • 部门分布表",
        "  • 人力成本估算（月/年）"
    ]
)

# ========== 幻灯片 9：功能 4 - SOP 文档 ==========
slide = add_content_slide(
    prs,
    "4️⃣ ISO 标准 SOP 文档",
    [
        "📋 符合 ISO 9001 质量管理体系标准",
        "",
        "📤 文档结构（10 部分）：",
        "  1. 文档信息  2. 目的  3. 适用范围",
        "  4. 引用文件  5. 术语定义  6. 职责",
        "  7. 工作程序  8. 相关文件  9. 记录  10. 修订历史",
        "",
        "📁 SOP 类别：",
        "  通用管理/人力资源/财务/安全/客服/设备/运营"
    ]
)

# ========== 幻灯片 10：已生成案例 ==========
slide = add_content_slide(
    prs,
    "📊 已生成案例 - 广州南湖水上乐园",
    [
        "项目信息：",
        "  • 业态：旅游景区 - 主题乐园",
        "  • 规模：中型",
        "  • 生成时间：2026-03-01",
        "",
        "生成内容：",
        "  • SOP 文档：17 个（~45KB）",
        "  • 人员编制方案：1 个（5.4KB）",
        "  • 完整文档包：1 个（52KB）",
        "",
        "SOP 示例：安全检查/应急管理/票务管理/接待服务等"
    ]
)

# ========== 幻灯片 11：效果对比 ==========
slide = add_content_slide(
    prs,
    "📈 效果对比",
    [
        "┌─────────────┬──────────┬────────────┬────────┐",
        "│    指标     │ 传统方式 │  使用本模型 │  提升  │",
        "├─────────────┼──────────┼────────────┼────────┤",
        "│ 文档制作时间 │  2-4 周   │  5-10 分钟  │ 99% ↑ │",
        "│ 人力成本    │  3-5 人   │    1 人     │ 80% ↓ │",
        "│ 标准化程度  │ 依赖经验 │  ISO 标准   │ 更规范 │",
        "│ 错误率      │  5-10%   │    <1%     │ 90% ↓ │",
        "└─────────────┴──────────┴────────────┴────────┘"
    ]
)

# ========== 幻灯片 12：使用方式 ==========
slide = add_two_column_slide(
    prs,
    "💻 使用方式",
    [
        "方式一：命令行运行",
        "",
        "cd ~/Desktop/文旅智能管理模型",
        "npm install",
        "npm start",
        "",
        "访问：http://localhost:8080"
    ],
    [
        "方式二：模块使用",
        "",
        "import TourismManagementModel",
        "",
        "model = new TourismManagementModel()",
        "result = await model.generateAll(projectInfo)",
        "model.exportDocuments(result.project.id)"
    ]
)

# ========== 幻灯片 13：适用场景 ==========
slide = add_content_slide(
    prs,
    "🎯 适用场景",
    [
        "🏗️ 新景区筹备",
        "   景区投资方/运营方 - 快速建立管理体系",
        "",
        "🏨 酒店开业准备",
        "   酒店管理公司 - 标准化运营流程",
        "",
        "🧳 旅行社设立",
        "   旅行社创始人 - 规范服务流程",
        "",
        "🏛️ 文化场馆运营",
        "   博物馆/美术馆 - 提升服务质量",
        "",
        "🏢 文旅综合体",
        "   综合体管理方 - 统一管理标准"
    ]
)

# ========== 幻灯片 14：技术优势 ==========
slide = add_content_slide(
    prs,
    "🔧 技术优势",
    [
        "🤖 智能化",
        "   AI 自动生成，减少人工干预",
        "",
        "📐 标准化",
        "   符合 ISO 9001 标准",
        "",
        "⚙️ 可定制",
        "   支持多种业态和规模",
        "",
        "💡 易用性",
        "   Web 界面，操作简单",
        "",
        "🔌 可扩展",
        "   模块化设计，易于扩展"
    ]
)

# ========== 幻灯片 15：开发进度 ==========
slide = add_content_slide(
    prs,
    "📅 开发进度",
    [
        "当前版本：v1.2",
        "总体进度：80%",
        "",
        "✅ 已完成：",
        "  • 智能组织架构生成（100%）",
        "  • 岗位职责自动生成（100%）",
        "  • 人员编制自动计算（100%）",
        "  • ISO 标准 SOP 文档（100%）",
        "  • Web 界面（100%）",
        "",
        "🚧 开发中：",
        "  • AI 智能预测（60%）",
        "  • 多项目对比（40%）",
        "  • 移动端适配（30%）"
    ]
)

# ========== 幻灯片 16：联系方式 ==========
slide = add_title_slide(
    prs,
    "📞 联系支持",
    "海哥（决策人）| 金融虾（开发）| 程序虾（技术支持）\n\n文旅智能管理模型 v1.2\n让文旅项目管理更智能、更高效！\n\n2026-04-15"
)

# 保存 PPT
output_path = "/Users/apple/Desktop/文旅智能管理模型/文旅智能管理模型_使用报告_v1.2.pptx"
prs.save(output_path)

print(f"✅ PPT 生成完成！")
print(f"📁 文件位置：{output_path}")
print(f"📊 幻灯片数量：{len(prs.slides)} 页")
