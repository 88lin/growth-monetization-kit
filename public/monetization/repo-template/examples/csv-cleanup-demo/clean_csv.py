#!/usr/bin/env python3
"""CSV 清洗去重与分组汇总示例（机会 A 接单外包的脱敏演示）。

仅使用 Python 标准库，无第三方依赖。典型场景：客户给的订单 / 线索表
存在空格、手机号带横线、邮箱大小写不一致、重复行，需要清洗后汇总。

用法：
    python3 clean_csv.py --input sample-input.csv --output cleaned.csv \
        --key 手机号 --phone-col 手机号 --email-col 邮箱 --group-by 渠道 --sum-col 金额

参数：
    --input      输入 CSV（utf-8 / utf-8-sig）
    --output     清洗结果输出路径
    --key        去重依据列（如手机号）；不传则不去重
    --phone-col  手机号列，清洗时去除空格 / 横线 / 括号，只保留数字
    --email-col  邮箱列，清洗时转小写
    --group-by   分组列（如渠道）；与 --sum-col 配合输出汇总表
    --sum-col    数值汇总列（如金额），按分组求和

注意：本脚本只做公开示例，不处理真实客户数据；真实交付时按客户字段调整。
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import OrderedDict
from pathlib import Path


def clean_cell(value: str) -> str:
    return (value or "").strip()


def normalize_phone(value: str) -> str:
    return re.sub(r"[^\d]", "", value or "")


def normalize_email(value: str) -> str:
    return (value or "").strip().lower()


def to_number(value: str) -> float:
    try:
        return float(str(value).replace(",", "").strip())
    except (ValueError, TypeError):
        return 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description="CSV 清洗去重与分组汇总示例")
    parser.add_argument("--input", required=True, help="输入 CSV 路径")
    parser.add_argument("--output", required=True, help="输出 CSV 路径")
    parser.add_argument("--key", help="去重依据列，如 手机号")
    parser.add_argument("--phone-col", help="手机号列，清洗为纯数字")
    parser.add_argument("--email-col", help="邮箱列，转小写")
    parser.add_argument("--group-by", help="分组列，如 渠道")
    parser.add_argument("--sum-col", help="汇总数值列，如 金额")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        print(f"ERROR: 输入文件不存在: {in_path}", file=sys.stderr)
        return 1

    with in_path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        headers = reader.fieldnames or []
        rows = list(reader)

    if not rows:
        print("ERROR: 输入 CSV 为空", file=sys.stderr)
        return 1

    # 1) 逐格清洗
    cleaned: list[dict[str, str]] = []
    for row in rows:
        new_row = {}
        for col in headers:
            val = clean_cell(row.get(col, ""))
            if args.phone_col and col == args.phone_col:
                val = normalize_phone(val)
            if args.email_col and col == args.email_col:
                val = normalize_email(val)
            new_row[col] = val
        cleaned.append(new_row)

    # 2) 按 key 去重，保留首条
    deduped = cleaned
    if args.key:
        if args.key not in headers:
            print(f"ERROR: 去重列不存在: {args.key}", file=sys.stderr)
            return 1
        seen: set[str] = set()
        deduped = []
        for row in cleaned:
            key = row.get(args.key, "")
            if key and key in seen:
                continue
            seen.add(key)
            deduped.append(row)

    # 3) 分组汇总
    if args.group_by and args.sum_col:
        if args.group_by not in headers or args.sum_col not in headers:
            print(f"ERROR: 分组 / 汇总列不存在: {args.group_by} / {args.sum_col}", file=sys.stderr)
            return 1
        groups: OrderedDict[str, dict[str, float]] = OrderedDict()
        for row in deduped:
            g = row.get(args.group_by, "") or "未填写"
            groups.setdefault(g, {"sum": 0.0, "count": 0})
            groups[g]["sum"] += to_number(row.get(args.sum_col, ""))
            groups[g]["count"] += 1
        out_rows = [
            {args.group_by: g, args.sum_col: f"{v['sum']:.2f}", "记录数": str(v["count"])}
            for g, v in groups.items()
        ]
        out_headers = [args.group_by, args.sum_col, "记录数"]
    else:
        out_rows = deduped
        out_headers = headers

    out_path = Path(args.output)
    with out_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=out_headers)
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"原始行数: {len(rows)}")
    print(f"去重后行数: {len(deduped)}")
    if args.group_by and args.sum_col:
        print(f"分组汇总: {len(out_rows)} 组 -> {out_path}")
        for r in out_rows:
            print(f"  {r[args.group_by]}: {r[args.sum_col]}（{r['记录数']} 条）")
    else:
        print(f"清洗结果: {len(out_rows)} 行 -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
