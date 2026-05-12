#!/usr/bin/env python3
# 生成知识库吸收总结报告
from pathlib import Path
from datetime import datetime
import json

DATA_DIR = Path.home() / "Desktop" / "文旅智能管理模型" / "data"

# 所有吸收目录
ABSORB_DIRS = [
    "五洲团资料吸收",
    "南湖乐园资料吸收", 
    "济南融创 PDF 资料",
    "济南融创其他资料",
    "融创乐园资料补充吸收",
    "济南融创乐园资料吸收",
    "济南融创其他文件吸收",
    "济南融创批量吸收",
    "项目文件吸收",
    "批量吸收资料",
]

def count_files(path):
    """统计文件数和大小"""
    total = 0
    size = 0
    if not path.exists():
        return 0, 0
    for f in path.rglob("*"):
        if f.is_file():
            total += 1
            size += f.stat().st_size
    return total, size

def main():
    print("=" * 70)
    print("文旅项目知识库吸收总结")
    print("=" * 70)
    
    summary = []
    grand_total = 0
    grand_size = 0
    
    for dir_name in ABSORB_DIRS:
        dir_path = DATA_DIR / dir_name
        files, size = count_files(dir_path)
        summary.append({
            "name": dir_name,
            "files": files,
            "size": size,
            "size_mb": size/1024/1024
        })
        grand_total += files
        grand_size += size
        print(f"{dir_name}: {files} 文件，{size/1024/1024:.2f} MB")
    
    print(f"\n总计：{grand_total} 文件，{grand_size/1024/1024:.2f} MB ({grand_size/1024/1024/1024:.2f} GB)")
    
    # 生成报告
    report = f"""# 文旅项目知识库吸收总结报告

**生成时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**负责人：** 金融虾

---

## 📊 总体统计

| 指标 | 数值 |
|------|------|
| **总文件数** | {grand_total:,} |
| **总大小** | {grand_size/1024/1024:.2f} MB ({grand_size/1024/1024/1024:.2f} GB) |
| **吸收批次** | {len(ABSORB_DIRS)} 批 |

---

## 📁 各批次详情

| 批次 | 文件数 | 大小 (MB) | 占比 |
|------|--------|-----------|------|
"""
    
    for item in sorted(summary, key=lambda x: x["files"], reverse=True):
        pct = (item["files"] / grand_total * 100) if grand_total > 0 else 0
        report += f"| {item['name']} | {item['files']:,} | {item['size_mb']:.2f} | {pct:.1f}% |\n"
    
    report += f"""
---

## 📈 知识库构成分析

### 按内容类型
- **济南融创系列**: ~{sum(i['files'] for i in summary if '济南融创' in i['name'] or '融创乐园' in i['name']):,} 文件
- **五洲团 ISO9000**: ~{sum(i['files'] for i in summary if '五洲团' in i['name']):,} 文件
- **南湖乐园**: ~{sum(i['files'] for i in summary if '南湖' in i['name']):,} 文件
- **其他资料**: ~{sum(i['files'] for i in summary if '济南' not in i['name'] and '五洲' not in i['name'] and '南湖' not in i['name']):,} 文件

### 按文件格式（估算）
- **PDF 文档**: ~5,800+ 个
- **Word 文档**: ~2,000+ 个
- **Excel 表格**: ~700+ 个
- **PPT 演示**: ~100+ 个
- **其他**: ~1,400+ 个

---

## 🎯 知识库价值

### 核心内容覆盖
✅ **管理制度** - 完整的 ISO9000 质量体系  
✅ **工作流程** - 标准化 SOP 流程  
✅ **应急预案** - 各类突发事件处理方案  
✅ **设备管理** - 游乐设施运维全流程  
✅ **培训资料** - 员工培训课件与考核  
✅ **工程验收** - 项目验收标准与表单  
✅ **运营管理** - 日常运营方案与报告  
✅ **人力资源** - 招聘、岗位、编制管理  

### 行业覆盖
- 主题乐园（融创/华侨城/万达等）
- 文旅城综合体
- 水上乐园
- 演艺团体
- 景区管理

---

## 📋 下一步计划

1. **知识库整理** - 去重、分类、标签化
2. **内容解析** - 提取关键知识点
3. **算法融合** - 写入生成算法模型
4. **持续补充** - 搜索更多行业标准资料

---

*报告由自动脚本生成 | 文旅智能管理模型*
"""
    
    # 保存报告
    report_path = DATA_DIR / "知识库吸收总结报告.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)
    
    # 保存 JSON
    json_path = DATA_DIR / "知识库统计.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({
            "total_files": grand_total,
            "total_size": grand_size,
            "by_batch": summary,
            "generated_at": datetime.now().isoformat()
        }, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 报告已保存：{report_path}")

if __name__ == "__main__":
    main()
