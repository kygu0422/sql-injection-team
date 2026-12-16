"""E 的修复版查询接口。与 B 共用数据、输入规则和页面。"""

import sqlite3

if __package__:
    from .web import create_app
else:
    from web import create_app


def search(db: sqlite3.Connection, keyword: str) -> list[tuple[int, str, float]]:
    """精确匹配，返回商品行列表。每行依次为编号、名称、价格。"""
    # TODO(E1) 自行设计修复版查询，保留合法商品名并遵守相同的返回格式。
    raise NotImplementedError("E1")


app = create_app("E", search)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5102, debug=False)
