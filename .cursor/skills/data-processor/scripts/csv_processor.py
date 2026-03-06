#!/usr/bin/env python3
"""
CSV 数据处理脚本
用法: python csv_processor.py <文件路径> <操作>

支持的操作:
  summary                    - 数据概览
  total_sales <列> <分组列>  - 按分组列统计某列的总和
  top <n> <排序列>           - 取前 n 行（按某列降序）

示例:
  python csv_processor.py sales.csv summary
  python csv_processor.py sales.csv total_sales revenue product
  python csv_processor.py sales.csv top 5 revenue
"""

import sys
import csv
import json
from collections import defaultdict


def load_csv(filepath: str) -> list[dict]:
    try:
        with open(filepath, encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"错误：文件不存在 → {filepath}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"错误：读取文件失败 → {e}", file=sys.stderr)
        sys.exit(1)


def summary(rows: list[dict]):
    if not rows:
        print("文件为空")
        return
    print(f"总行数：{len(rows)}")
    print(f"字段：{', '.join(rows[0].keys())}")


def total_sales(rows: list[dict], value_col: str, group_col: str):
    totals = defaultdict(float)
    for row in rows:
        try:
            key = row[group_col]
            val = float(row[value_col])
            totals[key] += val
        except (KeyError, ValueError):
            continue
    result = sorted(totals.items(), key=lambda x: x[1], reverse=True)
    print(f"\n按 [{group_col}] 统计 [{value_col}] 总和：\n")
    print(f"{'名称':<20} {'总计':>15}")
    print("-" * 36)
    for name, total in result:
        print(f"{name:<20} {total:>15,.2f}")


def top_n(rows: list[dict], n: int, sort_col: str):
    try:
        sorted_rows = sorted(rows, key=lambda r: float(r.get(sort_col, 0)), reverse=True)
    except ValueError:
        sorted_rows = sorted(rows, key=lambda r: r.get(sort_col, ""), reverse=True)
    print(f"\nTop {n}（按 {sort_col} 降序）：\n")
    headers = list(rows[0].keys()) if rows else []
    print("  ".join(f"{h:<15}" for h in headers))
    print("-" * (17 * len(headers)))
    for row in sorted_rows[:n]:
        print("  ".join(f"{row.get(h, ''):<15}" for h in headers))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    filepath = sys.argv[1]
    action = sys.argv[2]
    rows = load_csv(filepath)

    if action == "summary":
        summary(rows)
    elif action == "total_sales" and len(sys.argv) == 5:
        total_sales(rows, sys.argv[3], sys.argv[4])
    elif action == "top" and len(sys.argv) == 5:
        top_n(rows, int(sys.argv[3]), sys.argv[4])
    else:
        print(f"未知操作或参数不足：{' '.join(sys.argv[2:])}")
        print(__doc__)
        sys.exit(1)
