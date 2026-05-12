#!/usr/bin/env python3
# 批量复制其他格式文件
import shutil
from pathlib import Path
from datetime import datetime

src = Path.home() / "Desktop" / "🐻" / "济南"
dest = Path.home() / "Desktop" / "文旅智能管理模型" / "data" / "济南融创其他资料"

dest.mkdir(parents=True, exist_ok=True)

EXTS = {".xlsx", ".xls", ".pptx", ".ppt", ".docx", ".doc", ".csv", ".txt", ".md"}

count = 0
size = 0
by_ext = {}
errors = []

for f in src.rglob("*"):
    if f.suffix.lower() in EXTS:
        try:
            d = dest / f.name
            c = 1
            while d.exists():
                d = dest / f"{f.stem}_{c}{f.suffix}"
                c += 1
            shutil.copy2(f, d)
            count += 1
            size += d.stat().st_size
            
            ext = f.suffix.lower()
            if ext not in by_ext:
                by_ext[ext] = 0
            by_ext[ext] += 1
            
        except Exception as e:
            errors.append(f"{f}: {e}")

print(f"\n✅ 完成！")
print(f"总文件数：{count} 个")
print(f"总大小：{size/1024/1024:.2f} MB")
print("\n按格式统计:")
for ext, cnt in sorted(by_ext.items(), key=lambda x: x[1], reverse=True):
    print(f"  {ext}: {cnt} 个")
print(f"错误：{len(errors)} 个")
print(f"输出：{dest}")

# 保存报告
with open(dest / "吸收报告.md", "w", encoding="utf-8") as f:
    f.write(f"""# 济南融创其他资料吸收报告

**时间：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

- 总文件数：{count}
- 总大小：{size/1024/1024:.2f} MB

## 按格式统计
""")
    for ext, cnt in sorted(by_ext.items(), key=lambda x: x[1], reverse=True):
        f.write(f"- {ext}: {cnt} 个\n")
    f.write(f"\n- 错误数：{len(errors)}\n")
