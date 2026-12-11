#!/usr/bin/env python3
"""Validate language rules in the user-source recruitment workbook."""

from __future__ import annotations

import argparse
from pathlib import Path

from openpyxl import load_workbook


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook", type=Path)
    return parser.parse_args()


def expected_language(title: str, source: str) -> str | None:
    if source == "安中派遣" or "翻译" in title:
        return None
    if "主管" in title or "负责人" in title or title == "票务游客专员":
        return "中文、柬埔寨语"
    return "基础中文、基础英语"


def main() -> None:
    args = parse_args()
    workbook = load_workbook(args.workbook, data_only=True)
    assert workbook.sheetnames == ["招聘需求总表", "中心汇总", "招聘口径说明"]

    sheet = workbook["招聘需求总表"]
    assert sheet.max_row == 60
    assert sheet.max_column == 11
    assert sheet["A60"].value == "合计"
    assert sheet["E60"].value == 158
    assert sheet["I4"].value.startswith("招聘需求与岗位职责")

    checked = 0
    for row in range(5, 60):
        code = sheet.cell(row, 1).value
        title = str(sheet.cell(row, 4).value or "")
        source = str(sheet.cell(row, 7).value or "")
        if not code or code == "合计":
            continue
        language = expected_language(title, source)
        if language is None:
            if source == "安中派遣":
                assert sheet.cell(row, 9).value in (None, "")
            continue
        requirements = str(sheet.cell(row, 9).value or "")
        line = next(
            (part for part in requirements.splitlines() if part.startswith("2、语言：")),
            "",
        )
        assert language in line, (code, title, language, line)
        checked += 1

    notes = workbook["招聘口径说明"]
    assert notes["B16"].value == "主管/负责人 + 票务售票：中文 + 柬埔寨语"
    assert notes["C16"].value == "普通岗位：基础中文 + 基础英语；翻译岗保持原有专业语言要求"
    print(f"validated: {checked} language rows and 23 blank Antong roles")


if __name__ == "__main__":
    main()
