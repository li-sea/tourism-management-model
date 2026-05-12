#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文旅项目资料批量吸收脚本 - 增强版
支持吸收所有 Desktop 上的文旅相关资料
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path
import hashlib

# 配置
DESKTOP_BASE = Path.home() / "Desktop"
PROJECT_BASE = DESKTOP_BASE / "文旅智能管理模型"
OUTPUT_BASE = PROJECT_BASE / "data" / "批量吸收资料"

# 支持的文件扩展名（增强版）
SUPPORTED_EXTENSIONS = {
    # 文档
    ".doc", ".docx", ".txt", ".md", ".rtf",
    # 表格
    ".xls", ".xlsx", ".csv",
    # 演示文稿
    ".ppt", ".pptx", ".key",
    # PDF
    ".pdf",
    # 图片（可选）
    ".jpg", ".jpeg", ".png",
}

# 源文件夹配置
SOURCE_FOLDERS = [
    {
        "name": "🐻-济南融创",
        "path": DESKTOP_BASE / "🐻" / "济南",
        "category": "济南融创乐园文件"
    },
    {
        "name": "南湖 - 筹备资料",
        "path": DESKTOP_BASE / "南湖" / "南湖筹备资料",
        "category": "南湖乐园资料"
    },
    {
        "name": "南湖 - 应急脚本",
        "path": DESKTOP_BASE / "南湖" / "应急脚本",
        "category": "应急演练方案"
    },
    {
        "name": "南湖 - 培训课件",
        "path": DESKTOP_BASE / "南湖" / "培训课件",
        "category": "培训资料"
    },
    {
        "name": "南湖 - 运营表格",
        "path": DESKTOP_BASE / "南湖" / "运营表格",
        "category": "运营表格"
    },
    {
        "name": "南湖 - 游乐管理流程",
        "path": DESKTOP_BASE / "南湖" / "南湖筹备资料" / "游乐管理流程（已审核，可上 OA）",
        "category": "游乐管理流程"
    },
    {
        "name": "南湖 - 票务",
        "path": DESKTOP_BASE / "南湖" / "南湖筹备资料" / "票务（已审核，可上 OA）",
        "category": "票务管理"
    },
    {
        "name": "南湖 - 演艺部",
        "path": DESKTOP_BASE / "南湖" / "南湖筹备资料" / "演艺部",
        "category": "演艺管理"
    },
    {
        "name": "南湖 - 体系文件",
        "path": DESKTOP_BASE / "南湖" / "南湖筹备资料" / "体系文件",
        "category": "体系文件"
    },
]

def get_file_hash(file_path):
    """计算文件哈希值（用于去重）"""
    hasher = hashlib.md5()
    try:
        with open(file_path, 'rb') as f:
            buf = f.read(65536)
            hasher.update(buf)
        return hasher.hexdigest()
    except:
        return None

def scan_files(source_path):
    """扫描指定路径下的所有支持文件"""
    files = []
    if not source_path.exists():
        return files
    
    for root, dirs, filenames in os.walk(source_path):
        # 跳过隐藏目录和临时文件夹
        dirs[:] = [d for d in dirs if not d.startswith('.') and '临时' not in d and 'cache' not in d.lower()]
        
        for filename in filenames:
            ext = Path(filename).suffix.lower()
            if ext in SUPPORTED_EXTENSIONS:
                file_path = Path(root) / filename
                files.append(file_path)
    
    return files

def categorize_file(file_path, default_category):
    """根据文件路径和内容判断分类"""
    path_str = str(file_path).lower()
    name = file_path.name.lower()
    
    # 优先级分类
    if any(k in path_str for k in ["应急", "演练", "救援"]):
        return "应急预案"
    elif any(k in path_str for k in ["培训", "课件", "试卷"]):
        return "培训资料"
    elif any(k in path_str for k in ["流程", "程序", "sop"]):
        return "工作流程"
    elif any(k in path_str for k in ["制度", "规定", "办法", "规范"]):
        return "管理制度"
    elif any(k in path_str for k in ["职务", "岗位", "职位", "职责"]):
        return "职务说明书"
    elif any(k in path_str for k in ["表格", "表单", "台账", "记录"]):
        return "表格清单"
    elif any(k in path_str for k in ["设备", "设施", "工程"]):
        return "设备管理"
    elif any(k in path_str for k in ["票务", "门票", "售票"]):
        return "票务管理"
    elif any(k in path_str for k in ["演艺", "表演", "演出"]):
        return "演艺管理"
    elif any(k in path_str for k in ["餐饮", "商业", "二消"]):
        return "商业管理"
    elif any(k in path_str for k in ["安全", "消防", "vi 标识"]):
        return "安全管理"
    elif any(k in path_str for k in ["操盘", "规划", "方案"]):
        return "运营规划"
    elif file_path.suffix.lower() in [".xlsx", ".xls", ".csv"]:
        return "数据表格"
    elif file_path.suffix.lower() in [".ppt", ".pptx"]:
        return "演示文稿"
    elif file_path.suffix.lower() == ".pdf":
        return "PDF 文档"
    else:
        return default_category

def absorb_all():
    """执行批量吸收任务"""
    print("=" * 70)
    print("文旅项目资料批量吸收 - 增强版")
    print("=" * 70)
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
        "duplicates": 0,
        "errors": [],
        "start_time": datetime.now().isoformat()
    }
    
    # 已处理文件哈希（去重）
    processed_hashes = set()
    
    # 处理每个源文件夹
    for source in SOURCE_FOLDERS:
        source_name = source["name"]
        source_path = source["path"]
        default_category = source["category"]
        
        print(f"\n📁 处理源：{source_name}")
        print(f"   路径：{source_path}")
        
        if not source_path.exists():
            print(f"   ⚠️  文件夹不存在，跳过")
            continue
        
        files = scan_files(source_path)
        print(f"   找到 {len(files)} 个支持的文件")
        
        stats["by_source"][source_name] = {
            "files": 0,
            "size": 0,
            "categories": {}
        }
        
        for file_path in files:
            try:
                # 去重检查
                file_hash = get_file_hash(file_path)
                if file_hash and file_hash in processed_hashes:
                    stats["duplicates"] += 1
                    continue
                if file_hash:
                    processed_hashes.add(file_hash)
                
                # 判断分类
                category = categorize_file(file_path, default_category)
                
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
                
                stats["by_source"][source_name]["files"] += 1
                stats["by_source"][source_name]["size"] += file_size
                
                if category not in stats["by_source"][source_name]["categories"]:
                    stats["by_source"][source_name]["categories"][category] = 0
                stats["by_source"][source_name]["categories"][category] += 1
                
            except Exception as e:
                error_msg = f"{file_path}: {str(e)}"
                stats["errors"].append(error_msg)
                print(f"   ❌ 错误：{error_msg}")
        
        print(f"   ✅ 完成 {source_name} 处理")
    
    # 生成报告
    report = generate_report(stats)
    report_path = OUTPUT_BASE / "批量吸收报告.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)
    
    # 保存统计 JSON
    stats_path = OUTPUT_BASE / "吸收统计.json"
    with open(stats_path, "w", encoding="utf-8") as f:
        json.dump(stats, ensure_ascii=False, indent=2, fp=f)
    
    # 计算时间
    end_time = datetime.now()
    duration = (end_time - datetime.fromisoformat(stats["start_time"])).total_seconds()
    
    print()
    print("=" * 70)
    print("✅ 批量吸收完成！")
    print("=" * 70)
    print(f"总文件数：{stats['total_files']}")
    print(f"总大小：{stats['total_size'] / 1024 / 1024:.2f} MB")
    print(f"去重文件：{stats['duplicates']}")
    print(f"处理用时：{duration:.1f} 秒")
    print(f"输出目录：{OUTPUT_BASE}")
    print(f"报告文件：{report_path}")
    print()
    
    return stats

def generate_report(stats):
    """生成 Markdown 报告"""
    report = []
    report.append("# 文旅项目资料批量吸收报告")
    report.append("")
    report.append(f"**吸收时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"**负责人：** 金融虾")
    report.append(f"**处理用时：** {(datetime.fromisoformat(stats['end_time']) - datetime.fromisoformat(stats['start_time'])).total_seconds():.1f} 秒")
    report.append("")
    report.append("---")
    report.append("")
    report.append("## 📊 总吸收统计")
    report.append("")
    report.append("| 指标 | 数值 |")
    report.append("|------|------|")
    report.append(f"| 总文件数 | {stats['total_files']} |")
    report.append(f"| 总大小 | {stats['total_size'] / 1024 / 1024:.2f} MB |")
    report.append(f"| 去重文件 | {stats['duplicates']} |")
    report.append(f"| 分类数 | {len(stats['by_category'])} |")
    report.append(f"| 错误数 | {len(stats['errors'])} |")
    report.append("")
    report.append("### 按分类统计")
    report.append("")
    report.append("| 分类 | 文件数 | 大小 (MB) | 占比 |")
    report.append("|------|--------|-----------|------|")
    
    for category, data in sorted(stats["by_category"].items(), key=lambda x: x[1]["files"], reverse=True):
        size_mb = data["size"] / 1024 / 1024
        percentage = (data["files"] / stats["total_files"] * 100) if stats["total_files"] > 0 else 0
        report.append(f"| {category} | {data['files']} | {size_mb:.2f} | {percentage:.1f}% |")
    
    report.append("")
    report.append("### 按源文件夹统计")
    report.append("")
    report.append("| 源文件夹 | 文件数 | 大小 (MB) | 分类分布 |")
    report.append("|----------|--------|-----------|----------|")
    
    for source, data in stats["by_source"].items():
        size_mb = data["size"] / 1024 / 1024
        categories_str = ", ".join([f"{k}:{v}" for k, v in sorted(data["categories"].items(), key=lambda x: x[1], reverse=True)])
        report.append(f"| {source} | {data['files']} | {size_mb:.2f} | {categories_str} |")
    
    report.append("")
    report.append("## 📂 输出位置")
    report.append("")
    report.append("```")
    report.append(f"{OUTPUT_BASE}/")
    for category in sorted(stats["by_category"].keys()):
        report.append(f"├── {category}/")
    report.append("├── 批量吸收报告.md")
    report.append("└── 吸收统计.json")
    report.append("```")
    report.append("")
    
    if stats["errors"]:
        report.append("## ⚠️ 错误列表")
        report.append("")
        for error in stats["errors"][:20]:
            report.append(f"- {error}")
        if len(stats["errors"]) > 20:
            report.append(f"- ... 还有 {len(stats['errors']) - 20} 个错误")
        report.append("")
    
    report.append("---")
    report.append("")
    report.append("*报告由自动吸收脚本生成 | 文旅智能管理模型*")
    
    return "\n".join(report)

if __name__ == "__main__":
    absorb_all()
