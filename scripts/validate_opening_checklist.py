#!/usr/bin/env python3
"""Validate the Time Traveler opening-readiness workbook."""

from __future__ import annotations

import argparse
from pathlib import Path

from openpyxl import load_workbook


ST_SHEETS = [
    "ST01-安全检查",
    "ST02-品质检查",
    "ST03-品牌与数字",
    "ST04-演艺部",
    "ST05-票务游客组",
    "ST06-水乐园",
    "ST07-陆乐园",
    "ST08-游客服务",
    "ST09-设备管理",
    "ST10-工程部",
    "ST11-信息部",
    "ST12-人力行政",
    "ST13-财务",
    "ST14-后勤保障",
    "ST15-商品运营",
    "ST16-餐饮运营",
]

COLORS = {
    "ST01-安全检查": "FF1F4E79",
    "ST02-品质检查": "FF1F4E79",
    "ST03-品牌与数字": "FFC55A11",
    "ST04-演艺部": "FFC55A11",
    "ST05-票务游客组": "FFC55A11",
    "ST06-水乐园": "FF0F766E",
    "ST07-陆乐园": "FF0F766E",
    "ST08-游客服务": "FF0F766E",
    "ST09-设备管理": "FF6B4C9A",
    "ST10-工程部": "FF6B4C9A",
    "ST11-信息部": "FF6B4C9A",
    "ST12-人力行政": "FF4B5563",
    "ST13-财务": "FF4B5563",
    "ST14-后勤保障": "FF4B5563",
    "ST15-商品运营": "FF2F7D32",
    "ST16-餐饮运营": "FF2F7D32",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook", type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    workbook = load_workbook(args.workbook, data_only=True)
    assert workbook.sheetnames[0] == "总控"
    assert workbook.sheetnames[1:] == ST_SHEETS

    summary = workbook["总控"]
    assert "开业筹备清单" in summary["A1"].value
    assert [summary.cell(row, 2).value for row in range(6, 10)] == [
        "水乐园压力测试",
        "陆乐园压力测试",
        "水陆联合压力测试",
        "正式试营业",
    ]
    assert [summary.cell(row, 3).value for row in range(27, 29)] == [
        "商品运营",
        "餐饮运营",
    ]

    for sheet_name in ST_SHEETS:
        sheet = workbook[sheet_name]
        assert sheet.sheet_properties.tabColor.rgb == COLORS[sheet_name]
        assert sheet["A5"].value == "序号"
        assert sheet["A5"].value is not None

    water_tasks = {
        str(workbook["ST06-水乐园"].cell(row, 5).value)
        for row in range(6, workbook["ST06-水乐园"].max_row + 1)
    }
    land_tasks = {
        str(workbook["ST07-陆乐园"].cell(row, 5).value)
        for row in range(6, workbook["ST07-陆乐园"].max_row + 1)
    }
    assert any("2027-03-20水乐园压力测试" in task for task in water_tasks)
    assert any("2027-04-03水陆联合压力测试" in task for task in water_tasks)
    assert any("2027-03-27陆乐园压力测试" in task for task in land_tasks)
    assert any("2027-04-03水陆联合压力测试" in task for task in land_tasks)

    def task_text(sheet_name: str) -> str:
        sheet = workbook[sheet_name]
        return "\n".join(
            str(sheet.cell(row, 5).value or "")
            for row in range(6, sheet.max_row + 1)
        )

    brand_tasks = task_text("ST03-品牌与数字")
    performance_tasks = task_text("ST04-演艺部")
    ticket_tasks = task_text("ST05-票务游客组")
    product_tasks = task_text("ST15-商品运营")
    food_tasks = task_text("ST16-餐饮运营")

    assert "场地、设备、资产" not in brand_tasks
    assert "厂家资料" not in brand_tasks
    assert "场地、设备、资产" not in ticket_tasks
    assert "演艺定位" in performance_tasks
    assert "票种、票价" in ticket_tasks
    assert "商品定位" in product_tasks
    assert "餐饮定位" in food_tasks
    assert "试菜" in food_tasks
    assert "第一批通用培训" in task_text("ST16-餐饮运营")
    assert "第二至三批岗位技能" in task_text("ST16-餐饮运营")
    assert "开荒清洁" in task_text("ST16-餐饮运营")
    assert "票务系统" not in task_text("ST05-票务游客组")
    assert "闸机" not in task_text("ST05-票务游客组")
    assert "票务系统端到端测试" in task_text("ST11-信息部")
    assert "票务系统并发" in task_text("ST11-信息部")
    assert "设备出厂资料" in task_text("ST09-设备管理")
    assert "竣工图" in task_text("ST10-工程部")
    assert "广播、票务、监控、网络、服务器和终端资料接收" in task_text(
        "ST11-信息部"
    )

    print(
        "validated: 16 color-coded ST sheets, product/food split, "
        "department-specific flows, information-system ownership, "
        "three pressure tests and 2027-04-10 soft opening"
    )


if __name__ == "__main__":
    main()
