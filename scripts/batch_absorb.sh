#!/bin/bash
# 批量吸收脚本 - 去重并提取核心文件

DATA_DIR="data/批量吸收资料"
OUTPUT_DIR="data/已吸收核心文件"

mkdir -p "$OUTPUT_DIR"

echo "=== 开始批量吸收 ==="

# 处理工作流程目录 - 只保留无后缀的核心文件
echo "处理工作流程目录..."
for file in "$DATA_DIR/工作流程/"*.docx "$DATA_DIR/工作流程/"*.doc; do
  [ -f "$file" ] || continue
  basename=$(basename "$file")
  # 跳过重复版本（带_1、_2、_3 后缀的）
  if [[ "$basename" =~ _[0-9]+\.(docx|doc)$ ]]; then
    continue
  fi
  echo "  保留：$basename"
done

# 处理管理制度目录
echo "处理管理制度目录..."
for file in "$DATA_DIR/管理制度/"*.docx "$DATA_DIR/管理制度/"*.doc; do
  [ -f "$file" ] || continue
  basename=$(basename "$file")
  echo "  保留：$basename"
done

# 处理表格清单目录
echo "处理表格清单目录..."
for file in "$DATA_DIR/表格清单/"*; do
  [ -f "$file" ] || continue
  basename=$(basename "$file")
  echo "  保留：$basename"
done

echo "=== 吸收完成 ==="
