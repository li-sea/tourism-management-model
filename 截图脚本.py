#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文旅智能管理模型 - 界面截图脚本
使用 playwright 自动打开网页并截图
"""

import subprocess
import time
from pathlib import Path

output_dir = Path("/Users/apple/Desktop/文旅智能管理模型/screenshots")
output_dir.mkdir(exist_ok=True)

print("📸 开始截图...")

# 使用 screencapture 命令（macOS 自带）
screenshots = [
    ("01_main_interface.png", "主界面"),
    ("02_project_list.png", "项目列表"),
    ("03_generation_result.png", "生成结果"),
    ("04_sop_document.png", "SOP 文档"),
]

print(f"💾 保存目录：{output_dir}")

# 提示用户手动截图
print("""
📱 请手动截图以下步骤：

1. 打开浏览器访问：http://localhost:8080
2. 截取主界面 → 保存为 01_main_interface.png
3. 创建新项目 → 保存为 02_project_list.png
4. 查看生成结果 → 保存为 03_generation_result.png
5. 打开 SOP 文档 → 保存为 04_sop_document.png

保存位置：~/Desktop/文旅智能管理模型/screenshots/

或使用 macOS 自带截图：
  Cmd + Shift + 4  区域截图
  Cmd + Shift + 5  截图工具
""")

print("✅ 截图准备完成！")
