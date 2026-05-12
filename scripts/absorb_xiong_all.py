#!/usr/bin/env python3
# 🐻文件夹批量吸收脚本
import shutil
from pathlib import Path
from datetime import datetime
import json

DESKTOP = Path.home() / "Desktop"
SRC = DESKTOP / "🐻"
DEST = DESKTOP / "文旅智能管理模型" / "data" / "融创乐园资料补充吸收"

EXTS = {".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".pdf", ".txt", ".md", ".csv"}

# 跳过的文件夹
SKIP_DIRS = {'.DS_Store', '__MACOSX', 'cache', 'temp', '临时文件'}

def should_skip(path):
    return any(skip in str(path) for skip in SKIP_DIRS)

def categorize(path_str):
    """智能分类"""
    s = path_str.lower()
    if any(k in s for k in ["制度", "办法", "规定", "规范"]): return "管理制度"
    elif any(k in s for k in ["流程", "程序", "sop"]): return "工作流程"
    elif any(k in s for k in ["应急", "演练", "救援", "突发事件"]): return "应急预案"
    elif any(k in s for k in ["培训", "课件", "试卷"]): return "培训资料"
    elif any(k in s for k in ["设备", "设施", "工程"]): return "设备管理"
    elif any(k in s for k in ["验收", "提资"]): return "工程验收"
    elif any(k in s for k in ["运营", "运营测试"]): return "运营管理"
    elif any(k in s for k in ["销项", "清单"]): return "销项清单"
    elif any(k in s for k in ["方案", "计划"]): return "运营方案"
    elif any(k in s for k in ["报告", "分析", "周报"]): return "经营报告"
    elif any(k in s for k in ["招聘", "简历"]): return "人力资源"
    elif any(k in s for k in ["水乐园", "水世界"]): return "水乐园管理"
    elif any(k in s for k in ["跨园", "合肥"]): return "跨园培训"
    elif any(k in s for k in ["毛公山", "鳄鱼谷", "南澳岛", "版纳"]): return "项目资料"
    elif any(k in s for k in ["表单", "表格"]): return "表单模板"
    elif path_str.suffix.lower() in [".xlsx", ".xls", ".csv"]: return "数据表格"
    elif path_str.suffix.lower() in [".ppt", ".pptx"]: return "演示文稿"
    elif path_str.suffix.lower() == ".pdf": return "PDF 文档"
    else: return "其他文件"

def main():
    print("=" * 70)
    print("🐻 文件夹批量吸收 - 融创乐园资料补充")
    print("=" * 70)
    
    DEST.mkdir(parents=True, exist_ok=True)
    
    stats = {"total": 0, "size": 0, "by_category": {}, "by_source": {}, "errors": []}
    
    # 扫描所有文件
    all_files = []
    for f in SRC.rglob("*"):
        if f.is_file() and f.suffix.lower() in EXTS and not should_skip(f):
            all_files.append(f)
    
    print(f"找到 {len(all_files)} 个支持的文件\n")
    
    for i, f in enumerate(all_files):
        try:
            cat = categorize(str(f))
            dest_dir = DEST / cat
            dest_dir.mkdir(parents=True, exist_ok=True)
            
            dest = dest_dir / f.name
            c = 1
            while dest.exists():
                dest = dest_dir / f"{f.stem}_{c}{f.suffix}"
                c += 1
            
            shutil.copy2(f, dest)
            stats["total"] += 1
            stats["size"] += dest.stat().st_size
            
            if cat not in stats["by_category"]:
                stats["by_category"][cat] = 0
            stats["by_category"][cat] += 1
            
            # 记录源文件夹
            try:
                rel = f.relative_to(SRC)
                source = rel.parts[0] if len(rel.parts) > 1 else "根目录"
            except:
                source = "其他"
            
            if source not in stats["by_source"]:
                stats["by_source"][source] = 0
            stats["by_source"][source] += 1
            
            if stats["total"] % 500 == 0:
                print(f"已处理 {stats['total']} 个文件...")
                
        except Exception as e:
            stats["errors"].append(f"{f}: {e}")
    
    # 保存报告
    report = f"""# 🐻 文件夹批量吸收报告

**时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 统计
- 总文件数：{stats['total']}
- 总大小：{stats['size']/1024/1024:.2f} MB
- 错误数：{len(stats['errors'])}

## 按分类统计
"""
    for cat, cnt in sorted(stats["by_category"].items(), key=lambda x: x[1], reverse=True):
        report += f"- {cat}: {cnt} 个\n"
    
    report += "\n## 按源文件夹统计\n"
    for src, cnt in sorted(stats["by_source"].items(), key=lambda x: x[1], reverse=True)[:20]:
        report += f"- {src}: {cnt} 个\n"
    
    if len(stats["by_source"]) > 20:
        report += f"- ... 还有 {len(stats['by_source'])-20} 个文件夹\n"
    
    with open(DEST / "吸收报告.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    with open(DEST / "统计.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 完成！")
    print(f"总文件数：{stats['total']}")
    print(f"总大小：{stats['size']/1024/1024:.2f} MB")
    print(f"分类数：{len(stats['by_category'])}")
    print(f"输出：{DEST}")

if __name__ == "__main__":
    main()
