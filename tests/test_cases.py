"""在仓库根目录运行 python -m tests.test_cases。"""

import re
import unittest
from html import unescape
from unittest.mock import Mock

from demo import app_safe, app_vuln
from demo.web import evaluate

# 用例预期独立于页面的提示文案和实验数据定义。
EXPECTED = {
    "normal": ("Notebook", ("匹配 1 件", [101]), ("匹配 1 件", [101])),
    "quote": ("O'Reilly Guide", ("查询语法错误", []), ("匹配 1 件", [102])),
    "missing": ("Pencil", ("无匹配", []), ("无匹配", [])),
    "empty": ("（空）", ("请填写名称", []), ("请填写名称", [])),
    "long": ("X × 101", ("名称超长", []), ("名称超长", [])),
}


def observe(app, key):
    response = app.test_client().get("/", query_string={"case": key})
    if response.status_code != 200:
        raise AssertionError(f"{key} 请求失败，HTTP {response.status_code}")
    page = unescape(response.get_data(as_text=True))
    name = re.search(r"<code>(.*?)</code>", page).group(1)
    status = re.search(r"<h2[^>]*>(.*?)</h2>", page).group(1)
    ids = [int(value) for value in re.findall(r'data-id="(\d+)"', page)]
    return name, (status, ids)


def describe(outcome):
    status, ids = outcome
    return "、".join(f"#{n}" for n in ids) if ids else status


class CatalogTest(unittest.TestCase):
    def test_five_pairs(self):
        print("| 输入 | B 原版 | E 修复版 |")
        print("|---|---|---|")
        for key, (name, before, after) in EXPECTED.items():
            with self.subTest(case=key):
                left = observe(app_vuln.app, key)
                right = observe(app_safe.app, key)
                print(f"| {left[0]} | {describe(left[1])} | {describe(right[1])} |")
                self.assertEqual(left, (name, before))
                self.assertEqual(right, (name, after))

    def test_only_fixed_examples(self):
        for module in (app_vuln, app_safe):
            self.assertEqual(module.app.test_client().get("/?case=other").status_code, 400)
        with self.assertRaises(ValueError):
            app_vuln.search(None, "Other product")

    def test_validation_precedes_database(self):
        search = Mock(return_value=[])
        for value in (" ", "", "X" * 101):
            evaluate(value, search)
        search.assert_not_called()
        self.assertEqual(evaluate("X" * 100, search), ("无匹配", []))
        search.assert_called_once()

    def test_driver_receives_values_separately(self):
        db = Mock()
        for value in ("Notebook", "O'Reilly Guide"):
            app_safe.search(db, value)
            db.execute.assert_called_with(
                "SELECT id, name, price FROM products WHERE name = ?", (value,)
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
