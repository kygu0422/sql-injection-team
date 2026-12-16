"""E · 将商品名与固定查询模板分开传给 SQLite。"""

if __package__:
    from .web import create_app
else:
    from web import create_app

SQL = "SELECT id, name, price FROM products WHERE name = ?"


def search(db, keyword):
    return db.execute(SQL, (keyword,)).fetchall()


app = create_app("E", search)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5102, debug=False)
