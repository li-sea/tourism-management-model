#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量吸收 PDF 文档资料
功能：将 PDF 文档转换为 Markdown 并分类整理
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime

# 配置
PDF_DIR = Path("/Users/apple/Desktop/文旅智能管理模型/data/批量吸收资料/PDF 文档")
OUTPUT_DIR = Path("/Users/apple/Desktop/文旅智能管理模型/data/已吸收 PDF 文档")
LOG_FILE = Path("/Users/apple/Desktop/文旅智能管理模型/logs/pdf_absorb_log.md")

# 创建输出目录
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

def extract_text_from_pdf(pdf_path):
    """从 PDF 提取文本（简化版，使用 pypdf）"""
    try:
        from pypdf import PdfReader
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n\n"
        return text
    except ImportError:
        print(f"⚠️  pypdf 未安装，跳过 {pdf_path.name}")
        return None
    except Exception as e:
        print(f"❌ 读取失败 {pdf_path.name}: {e}")
        return None

def classify_pdf(filename, text):
    """根据文件名和内容分类"""
    # 基于文件名的分类规则
    name_lower = filename.lower()
    
    categories = {
        '设备': ['设备', '设施', '机械', '电气', '维护'],
        '安全': ['安全', '应急', '消防', '防护'],
        '培训': ['培训', '教学', '课程', '学习'],
        '管理': ['管理', '制度', '规范', '标准'],
        '设计': ['设计', '图纸', '规划', '方案'],
        '运营': ['运营', '经营', '营销', '推广'],
        '服务': ['服务', '客服', '接待', '引导'],
        '其他': []
    }
    
    for category, keywords in categories.items():
        if any(kw in name_lower for kw in keywords):
            return category
    
    return '其他'

def absorb_pdf(pdf_path):
    """吸收单个 PDF 文件"""
    print(f"📄 处理：{pdf_path.name}")
    
    # 提取文本
    text = extract_text_from_pdf(pdf_path)
    if not text:
        return None
    
    # 分类
    category = classify_pdf(pdf_path.name, text)
    
    # 创建输出文件
    output_name = pdf_path.stem + ".md"
    output_path = OUTPUT_DIR / category / output_name
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 写入 Markdown
    content = f"""# {pdf_path.stem}

**源文件:** {pdf_path.name}  
**吸收时间:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**分类:** {category}  
**页数:** 未知

---

## 文档内容

{text}

---

**吸收完成** ✅
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return {
        'file': pdf_path.name,
        'category': category,
        'output': str(output_path),
        'size': len(text)
    }

def main():
    """主函数"""
    print("🚀 开始批量吸收 PDF 文档...")
    print(f"📂 源目录：{PDF_DIR}")
    print(f"📁 输出目录：{OUTPUT_DIR}")
    print("=" * 60)
    
    # 获取所有 PDF 文件
    pdf_files = list(PDF_DIR.glob("*.pdf"))
    total = len(pdf_files)
    print(f"📊 发现 {total} 个 PDF 文件")
    print("=" * 60)
    
    # 吸收处理
    results = []
    success = 0
    failed = 0
    
    for i, pdf_path in enumerate(pdf_files[:100], 1):  # 先处理前 100 个
        print(f"\n[{i}/{total}]")
        result = absorb_pdf(pdf_path)
        if result:
            results.append(result)
            success += 1
            print(f"✅ 成功 - {result['category']} - {result['size']:,} 字符")
        else:
            failed += 1
            print(f"❌ 失败")
    
    # 生成报告
    print("\n" + "=" * 60)
    print("📊 吸收报告")
    print("=" * 60)
    print(f"总文件数：{total}")
    print(f"成功：{success}")
    print(f"失败：{failed}")
    print(f"成功率：{success/len(pdf_files[:100])*100:.1f}%")
    
    # 分类统计
    categories = {}
    for r in results:
        cat = r['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    print("\n分类统计:")
    for cat, count in sorted(categories.items()):
        print(f"  {cat}: {count}")
    
    # 写入日志
    report = f"""# PDF 文档吸收报告

**吸收时间:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**源目录:** {PDF_DIR}  
**输出目录:** {OUTPUT_DIR}

## 统计

- 总文件数：{total}
- 成功：{success}
- 失败：{failed}
- 成功率：{success/len(pdf_files[:100])*100:.1f}%

## 分类统计

| 分类 | 数量 |
|------|------|
"""
    for cat, count in sorted(categories.items()):
        report += f"| {cat} | {count} |\n"
    
    report += f"\n## 详细列表\n\n"
    for r in results:
        report += f"- ✅ {r['file']} → {r['category']}/\n"
    
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n📝 报告已写入：{LOG_FILE}")
    print("🎉 吸收完成！")

if __name__ == "__main__":
    main()
