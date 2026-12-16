"""B 的原版查询接口。仅在课程提供的内存商品库中练习。"""

import sqlite3

if __package__:
    from .web import create_app
else:
    from web import create_app


def search(db: sqlite3.Connection, keyword: str) -> list[tuple[int, str, float]]:
    """返回匹配的商品行，每行依次为编号、名称、价格。"""
    # TODO(B1) 实现原版的固定样例查询。不要在这里写页面或按样例硬编码结果。
    raise NotImplementedError("B1")


def describe_query(keyword: str) -> str:
    """给演示面板提供一段原版查询过程说明。"""
    # TODO(B2) 解释当前预设名称在查询中的位置。具体执行状态由页面单独展示。
    raise NotImplementedError("B2")


app = create_app("B", search, describe_query)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5101, debug=False)
