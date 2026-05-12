#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
南湖乐园资料吸收脚本
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path

DESKTOP = Path.home() / "Desktop"
OUTPUT = DESKTOP / "文旅智能管理模型" / "data" / "南湖乐园资料吸收"

SOURCES = [
    ("南湖筹备资料", DESKTOP / "南湖" / "南湖筹备资料"),
    ("应急脚本", DESKTOP / "南湖" / "应急脚本"),
    ("培训课件", DESKTOP / "南湖" / "培训课件"),
    ("运营表格", DESKTOP / "南湖" / "运营表格"),
]

EXTS = {".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".pdf", ".txt", ".md"}

def scan(path):
    files = []
    if not path.exists():
        return files
    for root, dirs, filenames in os.walk(path):
        dirs[:] = [d for d in dirs if not d.startswith('.') and '临时' not in d]
        for f in filenames:
            if Path(f).suffix.lower() in EXTS:
                files.append(Path(root) / f)
    return files

def main():
    print("=" * 60)
    print("南湖乐园资料吸收")
    print("=" * 60)
    
    OUTPUT.mkdir(parents=True, exist_ok=True)
    
    stats = {"total": 0, "size": 0, "by_source": {}, "by_category": {}, "errors": []}
    
    for name, src in SOURCES:
        print(f"\n处理：{name}")
        files = scan(src)
        print(f"  找到 {len(files)} 个文件")
        
        stats["by_source"][name] = len(files)
        
        for f in files:
            try:
                # 简单分类
                path_str = str(f).lower()
                if "应急" in path_str or "演练" in path_str:
                    cat = "应急预案"
                elif "培训" in path_str or "课件" in path_str:
                    cat = "培训资料"
                elif "流程" in path_str:
                    cat = "工作流程"
                elif "表格" in path_str or "运营" in path_str:
                    cat = "运营表格"
                else:
                    cat = "其他文件"
                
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
                
            except Exception as e:
                stats["errors"].append(f"{f}: {e}")
        
        print(f"  ✅ 完成")
    
    # 保存报告
    report = f"""# 南湖乐园资料吸收报告

**时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 统计
- 总文件数：{stats['total']}
- 总大小：{stats['size']/1024/1024:.2f} MB

## 按源统计
"""
    for name, count in stats["by_source"].items():
        report += f"- {name}: {count} 个\n"
    
    report += "\n## 按分类统计\n"
    for cat, count in stats["by_category"].items():
        report += f"- {cat}: {count} 个\n"
    
    with open(OUTPUT / "吸收报告.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    with open(OUTPUT / "统计.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 完成！总计 {stats['total']} 个文件，{stats['size']/1024/1024:.2f} MB")
    print(f"输出：{OUTPUT}")

if __name__ == "__main__":
    main()
