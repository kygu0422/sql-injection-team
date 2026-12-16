"""B 和 E 共用的数据。每次练习创建一份新的内存数据库。"""

import sqlite3

PRODUCTS = (
    (101, "Notebook", 12.50),
    (102, "O'Reilly Guide", 39.00),
    (103, "Notebook Pro", 25.00),
)

# 只让浏览器提交编号，超长值由程序生成。
CASES = {
    "normal": ("普通名称", "Notebook"),
    "quote": ("含单引号", "O'Reilly Guide"),
    "missing": ("无匹配", "Pencil"),
    "empty": ("空输入", ""),
    "long": ("超过上限", "X" * 101),
}


def open_catalog():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL)")
    db.executemany("INSERT INTO products VALUES (?, ?, ?)", PRODUCTS)
    db.commit()
    db.execute("PRAGMA query_only = ON")
    return db


if __name__ == "__main__":
    from contextlib import closing

    with closing(open_catalog()) as catalog:
        for product in catalog.execute("SELECT * FROM products ORDER BY id"):
            print(product)
