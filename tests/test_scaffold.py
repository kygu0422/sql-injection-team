"""只验证公共页面接线，不代替 E 的实验测试。"""

import unittest

from demo import app_safe, app_vuln
from demo.seed import CASES


class ScaffoldTest(unittest.TestCase):
    def test_case_navigation(self):
        for module in (app_vuln, app_safe):
            client = module.app.test_client()
            for key in CASES:
                with self.subTest(app=module.__name__, case=key):
                    page = client.get("/", query_string={"case": key})
                    self.assertEqual(page.status_code, 200)
                    self.assertIn(f'?case={key}" aria-current="page"', page.get_data(as_text=True))
            self.assertEqual(client.get("/?case=unknown").status_code, 400)
