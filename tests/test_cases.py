"""E 的测试接口。运行 python -m tests.test_cases 检查待办。"""

import unittest
from dataclasses import dataclass

from flask import Flask

from demo import app_safe, app_vuln
from demo.seed import CASES


@dataclass(frozen=True)
class Observation:
    """一次页面请求的真实结果。保留所有编号，便于发现多余的匹配。"""

    status: str
    ids: tuple[int, ...]


def observe(app: Flask, key: str) -> Observation:
    """key 是 CASES 的键，app 取 app_vuln.app 或 app_safe.app。"""
    # TODO(E2) 从实际响应读取状态与编号。遇到未完成的页面时要明确报告。
    raise NotImplementedError("E2")


class CatalogTest(unittest.TestCase):
    def test_five_pairs(self):
        # TODO(E3) 两个 app 各跑完 CASES，分别核对状态和完整编号列表。
        self.skipTest("待完成 E3 · 五组对照")

    def test_validation(self):
        # TODO(E4) 自行选择靠近输入长度上限的边界值，检查是否进入查询。
        self.skipTest("待完成 E4 · 边界验证")

    def test_binding(self):
        # TODO(E5) 检查 E 版对不同商品名的数据库调用方式。补充独立证据。
        self.skipTest("待完成 E5 · 调用检查")


if __name__ == "__main__":
    unittest.main(verbosity=2)
