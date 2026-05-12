#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
济南融创乐园资料吸收脚本 - 分批处理
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path

DESKTOP = Path.home() / "Desktop"
OUTPUT = DESKTOP / "文旅智能管理模型" / "data" / "济南融创乐园资料吸收"

SOURCES = [
    ("二消文件", DESKTOP / "🐻" / "济南" / "二消文件", "商业管理"),
    ("操盘思路", DESKTOP / "🐻" / "济南" / "操盘思路", "运营规划"),
    ("导标 VI", DESKTOP / "🐻" / "济南" / "导标、vi 标示", "安全管理"),
]

EXTS = {".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".pdf", ".txt", ".md", ".csv"}

def scan(path):
    files = []
    if not path.exists():
        return files
    for root, dirs, filenames in os.walk(path):
        dirs[:] = [d for d in dirs if not d.startswith('.') and '临时' not in d and 'cache' not in d.lower()]
        for f in filenames:
            if Path(f).suffix.lower() in EXTS:
                files.append(Path(root) / f)
    return files

def main():
    print("=" * 60)
    print("济南融创乐园资料吸收")
    print("=" * 60)
    
    OUTPUT.mkdir(parents=True, exist_ok=True)
    
    stats = {"total": 0, "size": 0, "by_source": {}, "by_category": {}, "errors": []}
    
    for name, src, default_cat in SOURCES:
        print(f"\n处理：{name}")
        files = scan(src)
        print(f"  找到 {len(files)} 个文件")
        
        stats["by_source"][name] = {"count": len(files), "categories": {}}
        
        for f in files:
            try:
                path_str = str(f).lower()
                
                # 智能分类
                if any(k in path_str for k in ["餐饮", "商业", "二消", "收入"]):
                    cat = "商业管理"
                elif any(k in path_str for k in ["操盘", "规划", "方案", "策略"]):
                    cat = "运营规划"
                elif any(k in path_str for k in ["设备", "台账", "价格"]):
                    cat = "设备管理"
                elif any(k in path_str for k in ["vi", "标识", "标牌", "安全"]):
                    cat = "安全管理"
                elif any(k in path_str for k in ["票务", "门票", "转化率"]):
                    cat = "票务管理"
                elif f.suffix.lower() in [".xlsx", ".xls", ".csv"]:
                    cat = "数据表格"
                elif f.suffix.lower() in [".ppt", ".pptx"]:
                    cat = "演示文稿"
                elif f.suffix.lower() == ".pdf":
                    cat = "PDF 文档"
                else:
                    cat = default_cat
                
                dest_dir = OUTPUT / cat
                dest_dir.mkdir(parents=True, exist_ok=True)
                
                dest = dest_dir / f.name
                counter = 1
                while dest.exists():
                    dest = dest_dir / f"{f.stem}_{counter}{f.suffix}"
                    counter += 1
                
                shutil.copy2(f, dest)
                stats["total"] += 1
                stats["size"] += dest.stat().st_size
                
                if cat not in stats["by_category"]:
                    stats["by_category"][cat] = 0
                stats["by_category"][cat] += 1
                
                if cat not in stats["by_source"][name]["categories"]:
                    stats["by_source"][name]["categories"][cat] = 0
                stats["by_source"][name]["categories"][cat] += 1
                
            except Exception as e:
                stats["errors"].append(f"{f}: {e}")
        
        print(f"  ✅ 完成")
    
    # 保存报告
    report = f"""# 济南融创乐园资料吸收报告

**时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 统计
- 总文件数：{stats['total']}
- 总大小：{stats['size']/1024/1024:.2f} MB
- 错误数：{len(stats['errors'])}

## 按源统计
"""
    for name, data in stats["by_source"].items():
        report += f"\n### {name}\n"
        report += f"- 文件数：{data['count']}\n"
        report += "- 分类：\n"
        for cat, count in data["categories"].items():
            report += f"  - {cat}: {count}\n"
    
    report += "\n## 按分类统计\n"
    for cat, count in sorted(stats["by_category"].items(), key=lambda x: x[1], reverse=True):
        report += f"- {cat}: {count} 个\n"
    
    if stats["errors"]:
        report += f"\n## 错误 ({len(stats['errors'])})\n"
        for e in stats["errors"][:20]:
            report += f"- {e}\n"
    
    with open(OUTPUT / "吸收报告.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    with open(OUTPUT / "统计.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 完成！总计 {stats['total']} 个文件，{stats['size']/1024/1024:.2f} MB")
    print(f"输出：{OUTPUT}")

if __name__ == "__main__":
    main()
