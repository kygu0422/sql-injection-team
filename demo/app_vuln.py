"""B 的原版查询接口。仅在课程提供的内存商品库中练习。"""

import sqlite3

if __package__:
    from .web import create_app
else:
    from web import create_app


def _query_for(keyword: str) -> str:
    # B 版故意拼接输入，供固定样例演示注入效果。
    return f"SELECT id, name, price FROM products WHERE name = '{keyword}'"


def search(db: sqlite3.Connection, keyword: str) -> list[tuple[int, str, float]]:
    """返回匹配的商品行，每行依次为编号、名称、价格。"""
    return db.execute(_query_for(keyword)).fetchall()


def describe_query(keyword: str) -> str:
    """给演示面板提供一段原版查询过程说明。"""
    if not keyword.strip():
        return "输入为空，在校验阶段被拦截，没有执行数据库查询。"

    if len(keyword) > 100:
        return "输入超过 100 个字符，在校验阶段被拦截，没有执行数据库查询。"

    statement = f"构造的查询语句是：{_query_for(keyword)}。"
    if "'" in keyword:
        return statement + "当前名称中的单引号提前结束了 SQL 字符串，导致查询语法错误。"
    return statement + f"这条语句在商品表中查找名称恰好等于 {keyword} 的商品。"


app = create_app("B", search, describe_query)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5101, debug=False)
