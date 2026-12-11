#!/usr/bin/env python3
"""Validate the Xigang resort organization and recruitment workbook."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook


ANTONG_ROLES = {
    "PM-001": ("项目经理", 1),
    "SQ-001": ("安全总监", 1),
    "MK-001": ("市场总监", 1),
    "MK-101": ("营销主管", 2),
    "MK-301": ("演艺主管", 1),
    "OP-001": ("运营总监", 1),
    "OP-W01": ("运营主管", 1),
    "SP-001": ("设备总监", 1),
    "SP-101": ("维修工程师", 2),
    "SP-102": ("水质检测", 1),
    "SP-103": ("电器工程师", 2),
    "SP-104": ("维修技师", 8),
    "MG-001": ("行政总监", 1),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook", type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    workbook = load_workbook(args.workbook, data_only=True, read_only=True)
    worksheet = workbook["招聘需求总表"]
    assert worksheet.max_row == 60

    role_rows = 0
    source_totals = Counter()
    roles_by_code = {}
    for row in range(5, 60):
        code = worksheet.cell(row, 1).value
        if not code or code == "合计":
            continue
        role_rows += 1
        count = worksheet.cell(row, 5).value
        source = worksheet.cell(row, 7).value
        roles_by_code[code] = (worksheet.cell(row, 4).value, count, source)
        if isinstance(count, int) and source:
            source_totals[source] += count

    assert role_rows == 55
    assert source_totals == {
        "安中派遣": 23,
        "本地招聘": 117,
        "度假区调配": 18,
    }

    for code, expected in ANTONG_ROLES.items():
        title, count, source = roles_by_code[code]
        assert (title, count, source) == (*expected, "安中派遣")
        row = next(
            index
            for index in range(5, 60)
            if worksheet.cell(index, 1).value == code
        )
        assert worksheet.cell(row, 6).value is None
        assert all(worksheet.cell(row, column).value is None for column in range(8, 19))

    assert roles_by_code["MG-103"] == ("人力资源专员", 2, "度假区调配")
    assert roles_by_code["MG-104"] == ("翻译", 2, "度假区调配")
    assert roles_by_code["SP-105"] == ("本地维修技工", 16, "本地招聘")
    assert worksheet["E60"].value == 158

    print("validated: 55 role rows, 158 people, 23/117/18 source split")


if __name__ == "__main__":
    main()
