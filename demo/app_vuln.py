"""B · 只对课内预设商品名复现旧查询的解析错误。"""

if __package__:
    from .seed import CASES
    from .web import create_app
else:
    from seed import CASES
    from web import create_app


def search(db, keyword):
    # 故意保留原稿中的旧写法，限制为教材给出的固定字面值。
    if keyword not in {value for _, value in CASES.values()}:
        raise ValueError("旧版仅接受教材中的固定样例")
    sql = f"SELECT id, name, price FROM products WHERE name = '{keyword}'"
    return db.execute(sql).fetchall()


app = create_app("B", search)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5101, debug=False)
