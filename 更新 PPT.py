#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文旅智能管理模型 - PPT 更新脚本（添加截图）
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pathlib import Path

# 加载现有 PPT
ppt_path = "/Users/apple/Desktop/文旅智能管理模型/文旅智能管理模型_使用报告_v1.2.pptx"
prs = Presentation(ppt_path)

# 截图目录
screenshot_dir = Path("/Users/apple/Desktop/文旅智能管理模型/screenshots")

def add_image_slide(prs, title, image_path):
    """添加图片页"""
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # 空白布局
    slide.shapes.title.text = title
    
    if Path(image_path).exists():
        # 添加图片
        left = Inches(1)
        top = Inches(2)
        width = Inches(11)
        height = Inches(5)
        slide.shapes.add_picture(str(image_path), left, top, width, height)
        print(f"✅ 添加图片：{image_path}")
    else:
        # 添加占位符文本
        textbox = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11), Inches(3))
        tf = textbox.text_frame
        p = tf.add_paragraph()
        p.text = f"📸 截图位置\n\n文件：{image_path}\n\n请将实际截图放入 screenshots/ 目录后重新生成"
        p.alignment = PP_ALIGN.CENTER
        print(f"⚠️ 图片不存在：{image_path}")
    
    return slide

# 在封面后添加界面截图页
print("📸 添加界面截图...")

# 截图列表
screenshots = [
    ("🖥️ 操作界面 - 主界面", screenshot_dir / "01_main_interface.png"),
    ("📋 操作界面 - 项目列表", screenshot_dir / "02_project_list.png"),
    ("✨ 操作界面 - 生成结果", screenshot_dir / "03_generation_result.png"),
    ("📄 成果展示 - SOP 文档", screenshot_dir / "04_sop_document.png"),
]

# 在第 1 页（封面）后插入截图页
insert_index = 1
for title, img_path in screenshots:
    add_image_slide(prs, title, img_path)

# 保存更新后的 PPT
output_path = "/Users/apple/Desktop/文旅智能管理模型/文旅智能管理模型_使用报告_v1.2_完整版.pptx"
prs.save(output_path)

print(f"\n✅ PPT 更新完成！")
print(f"📁 文件位置：{output_path}")
print(f"📊 幻灯片数量：{len(prs.slides)} 页")
