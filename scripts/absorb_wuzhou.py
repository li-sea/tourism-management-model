#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
五洲团资料批量吸收脚本
将 Desktop 上的 1/2/3 文件夹资料吸收到文旅项目 data 目录
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path

# 配置
DESKTOP_BASE = Path.home() / "Desktop"
OUTPUT_BASE = Path.home() / "Desktop" / "文旅智能管理模型" / "data" / "五洲团资料吸收"

# 分类映射
CATEGORY_MAP = {
    "01-工作流程 OK": "工作流程",
    "02－管理制度": "管理制度", 
    "03－职务说明书": "职务说明书",
    "04-表格清单": "表格清单",
    "工程设备": "工程设备",
    "管理制度文件": "管理制度",
}

# 支持的文件扩展名
SUPPORTED_EXTENSIONS = {".doc", ".docx", ".txt", ".md", ".pdf"}

def scan_files(source_path):
    """扫描指定路径下的所有支持文件"""
    files = []
    if not source_path.exists():
        return files
    
    for root, dirs, filenames in os.walk(source_path):
        # 跳过隐藏目录和冲突文件夹
        dirs[:] = [d for d in dirs if not d.startswith('.') and '冲突' not in d]
        
        for filename in filenames:
            ext = Path(filename).suffix.lower()
            if ext in SUPPORTED_EXTENSIONS:
                files.append(Path(root) / filename)
    
    return files

def categorize_file(file_path):
    """根据文件路径判断分类"""
    path_str = str(file_path)
    
    for key, category in CATEGORY_MAP.items():
        if key in path_str:
            return category
    
    # 默认分类
    if "流程" in path_str or "程序" in path_str.lower():
        return "工作流程"
    elif "制度" in path_str or "规定" in path_str or "管理" in path_str:
        return "管理制度"
    elif "职务" in path_str or "岗位" in path_str or "职位" in path_str:
        return "职务说明书"
    elif "表格" in path_str or "表单" in path_str or "R-" in path_str:
        return "表格清单"
    elif "设备" in path_str or "工程" in path_str:
        return "工程设备"
    else:
        return "其他文件"

def absorb_files():
    """执行吸收任务"""
    print("=" * 60)
    print("五洲团资料批量吸收")
    print("=" * 60)
    print(f"开始时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # 创建输出目录
    OUTPUT_BASE.mkdir(parents=True, exist_ok=True)
    
    # 统计
    stats = {
        "total_files": 0,
        "total_size": 0,
        "by_category": {},
        "by_source": {},
        "errors": []
    }
    
    # 源文件夹
    sources = [
        ("1", DESKTOP_BASE / "1"),
        ("2", DESKTOP_BASE / "2"),
        ("3", DESKTOP_BASE / "3"),
    ]
    
    for source_name, source_path in sources:
        print(f"\n📁 处理源文件夹：{source_name}/")
        print(f"   路径：{source_path}")
        
        if not source_path.exists():
            print(f"   ⚠️  文件夹不存在，跳过")
            continue
        
        files = scan_files(source_path)
        print(f"   找到 {len(files)} 个支持的文件")
        
        stats["by_source"][source_name] = {
            "files": len(files),
            "categories": {}
        }
        
        for file_path in files:
            try:
                # 判断分类
                category = categorize_file(file_path)
                
                # 创建分类目录
                category_dir = OUTPUT_BASE / category
                category_dir.mkdir(parents=True, exist_ok=True)
                
                # 复制文件
                dest_file = category_dir / file_path.name
                
                # 处理重名
                counter = 1
                while dest_file.exists():
                    stem = file_path.stem
                    suffix = file_path.suffix
                    dest_file = category_dir / f"{stem}_{counter}{suffix}"
                    counter += 1
                
                shutil.copy2(file_path, dest_file)
                
                # 更新统计
                file_size = dest_file.stat().st_size
                stats["total_files"] += 1
                stats["total_size"] += file_size
                
                if category not in stats["by_category"]:
                    stats["by_category"][category] = {"files": 0, "size": 0}
                stats["by_category"][category]["files"] += 1
                stats["by_category"][category]["size"] += file_size
                
                if category not in stats["by_source"][source_name]["categories"]:
                    stats["by_source"][source_name]["categories"][category] = 0
                stats["by_source"][source_name]["categories"][category] += 1
                
            except Exception as e:
                error_msg = f"{file_path}: {str(e)}"
                stats["errors"].append(error_msg)
                print(f"   ❌ 错误：{error_msg}")
        
        print(f"   ✅ 完成 {source_name}/ 处理")
    
    # 生成报告
    report = generate_report(stats)
    report_path = OUTPUT_BASE / "五洲团资料吸收报告.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)
    
    # 保存统计 JSON
    stats_path = OUTPUT_BASE / "吸收统计.json"
    with open(stats_path, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    
    print()
    print("=" * 60)
    print("✅ 吸收完成！")
    print("=" * 60)
    print(f"总文件数：{stats['total_files']}")
    print(f"总大小：{stats['total_size'] / 1024 / 1024:.2f} MB")
    print(f"输出目录：{OUTPUT_BASE}")
    print(f"报告文件：{report_path}")
    print()
    
    return stats

def generate_report(stats):
    """生成 Markdown 报告"""
    report = []
    report.append("# 五洲团资料吸收报告")
    report.append("")
    report.append(f"**吸收时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"**负责人：** 金融虾")
    report.append("")
    report.append("---")
    report.append("")
    report.append("## 📊 总吸收统计")
    report.append("")
    report.append(f"| 指标 | 数值 |")
    report.append(f"|------|------|")
    report.append(f"| 总文件数 | {stats['total_files']} |")
    report.append(f"| 总大小 | {stats['total_size'] / 1024 / 1024:.2f} MB |")
    report.append(f"| 分类数 | {len(stats['by_category'])} |")
    report.append("")
    report.append("### 按分类统计")
    report.append("")
    report.append("| 分类 | 文件数 | 大小 (MB) |")
    report.append("|------|--------|-----------|")
    
    for category, data in sorted(stats["by_category"].items()):
        size_mb = data["size"] / 1024 / 1024
        report.append(f"| {category} | {data['files']} | {size_mb:.2f} |")
    
    report.append("")
    report.append("### 按源文件夹统计")
    report.append("")
    report.append("| 源文件夹 | 文件数 | 分类分布 |")
    report.append("|----------|--------|----------|")
    
    for source, data in stats["by_source"].items():
        categories_str = ", ".join([f"{k}:{v}" for k, v in data["categories"].items()])
        report.append(f"| {source}/ | {data['files']} | {categories_str} |")
    
    report.append("")
    report.append("## 📂 输出位置")
    report.append("")
    report.append("```")
    report.append(f"{OUTPUT_BASE}/")
    report.append("├── 工作流程/")
    report.append("├── 管理制度/")
    report.append("├── 职务说明书/")
    report.append("├── 表格清单/")
    report.append("├── 工程设备/")
    report.append("├── 其他文件/")
    report.append("├── 五洲团资料吸收报告.md")
    report.append("└── 吸收统计.json")
    report.append("```")
    report.append("")
    
    if stats["errors"]:
        report.append("## ⚠️ 错误列表")
        report.append("")
        for error in stats["errors"][:20]:  # 只显示前 20 个错误
            report.append(f"- {error}")
        if len(stats["errors"]) > 20:
            report.append(f"- ... 还有 {len(stats['errors']) - 20} 个错误")
        report.append("")
    
    report.append("---")
    report.append("")
    report.append("*报告由自动吸收脚本生成*")
    
    return "\n".join(report)

if __name__ == "__main__":
    absorb_files()
