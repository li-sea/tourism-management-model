#!/usr/bin/env python3
# 简单批量复制 PDF 文件
import shutil
from pathlib import Path
from datetime import datetime

src = Path.home() / "Desktop" / "🐻" / "济南"
dest = Path.home() / "Desktop" / "文旅智能管理模型" / "data" / "济南融创 PDF 资料"

dest.mkdir(parents=True, exist_ok=True)

count = 0
size = 0
errors = []

for f in src.rglob("*.pdf"):
    try:
        d = dest / f.name
        c = 1
        while d.exists():
            d = dest / f"{f.stem}_{c}.pdf"
            c += 1
        shutil.copy2(f, d)
        count += 1
        size += d.stat().st_size
        if count % 500 == 0:
            print(f"已处理 {count} 个 PDF...")
    except Exception as e:
        errors.append(f"{f}: {e}")

print(f"\n✅ 完成！")
print(f"PDF 文件：{count} 个")
print(f"总大小：{size/1024/1024:.2f} MB")
print(f"错误：{len(errors)} 个")
print(f"输出：{dest}")

# 保存报告
with open(dest / "吸收报告.md", "w", encoding="utf-8") as f:
    f.write(f"""# 济南融创 PDF 资料吸收报告

**时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

- PDF 文件数：{count}
- 总大小：{size/1024/1024:.2f} MB
- 错误数：{len(errors)}
""")
