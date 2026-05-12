#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
继续吸收剩余 PDF 文档（从第 101 个开始）
"""

import os
from pathlib import Path
from datetime import datetime
from pypdf import PdfReader

# 配置
PDF_DIR = Path("/Users/apple/Desktop/文旅智能管理模型/data/批量吸收资料/PDF 文档")
OUTPUT_DIR = Path("/Users/apple/Desktop/文旅智能管理模型/data/已吸收 PDF 文档")
LOG_FILE = Path("/Users/apple/Desktop/文旅智能管理模型/logs/pdf_absorb_log_continue.md")

def extract_text(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n\n"
        return text.strip()
    except Exception as e:
        return None

def classify(filename, text):
    name = filename.lower()
    
    # 基于文件名分类
    if any(k in name for k in ['设备', '设施', '机械', '电气', '维护']):
        return '设备'
    elif any(k in name for k in ['安全', '应急', '消防', '防护']):
        return '安全'
    elif any(k in name for k in ['培训', '教学', '课程']):
        return '培训'
    elif any(k in name for k in ['管理', '制度', '规范', '标准']):
        return '管理'
    elif any(k in name for k in ['设计', '图纸', '规划', '方案']):
        return '设计'
    elif any(k in name for k in ['运营', '经营', '营销']):
        return '运营'
    elif any(k in name for k in ['服务', '客服', '接待']):
        return '服务'
    elif any(k in name for k in ['施工', '结构', '建筑']):
        return '施工'
    elif any(k in name for k in ['景观', '绿化', '园林']):
        return '景观'
    else:
        return '其他'

def main():
    print("🚀 继续吸收 PDF 文档（从第 101 个开始）...")
    
    # 获取所有 PDF
    pdf_files = sorted(list(PDF_DIR.glob("*.pdf")))
    total = len(pdf_files)
    
    # 跳过前 100 个
    start_idx = 100
    remaining = pdf_files[start_idx:]
    
    print(f"总文件：{total}")
    print(f"已处理：{start_idx}")
    print(f"剩余：{len(remaining)}")
    print("=" * 60)
    
    results = []
    categories = {}
    
    for i, pdf_path in enumerate(remaining, start_idx + 1):
        print(f"[{i}/{total}] {pdf_path.name[:50]}...")
        
        text = extract_text(pdf_path)
        if not text:
            print(f"  ❌ 读取失败")
            continue
        
        category = classify(pdf_path.name, text)
        categories[category] = categories.get(category, 0) + 1
        
        # 创建输出
        out_dir = OUTPUT_DIR / category
        out_dir.mkdir(parents=True, exist_ok=True)
        
        out_file = out_dir / f"{pdf_path.stem}.md"
        content = f"# {pdf_path.stem}\n\n**源文件:** {pdf_path.name}\n**吸收时间:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n**分类:** {category}\n\n---\n\n{text}\n"
        
        with open(out_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        results.append({'file': pdf_path.name, 'category': category, 'chars': len(text)})
        print(f"  ✅ {category} - {len(text):,}字符")
        
        # 每 100 个保存一次日志
        if i % 100 == 0:
            save_log(results, categories, total, i)
            print(f"  📝 日志已保存")
    
    # 最终报告
    save_log(results, categories, total, total)
    
    print("\n" + "=" * 60)
    print("📊 吸收完成")
    print(f"成功：{len(results)}")
    print("\n分类:")
    for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {count}")

def save_log(results, categories, total, processed):
    report = f"""# PDF 吸收报告（续）

**时间:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**进度:** {processed}/{total}

## 分类

| 分类 | 数量 |
|------|------|
"""
    for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
        report += f"| {cat} | {count} |\n"
    
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        f.write(report)

if __name__ == "__main__":
    main()
