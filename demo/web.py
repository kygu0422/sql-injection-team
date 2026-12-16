"""两版共用的请求处理、输入校验和展示。"""

from contextlib import closing
import sqlite3

from flask import Flask, abort, render_template, request

if __package__:
    from .seed import CASES, PRODUCTS, open_catalog
else:
    from seed import CASES, PRODUCTS, open_catalog


def evaluate(keyword, search):
    if not keyword.strip():
        return "请填写名称", []
    if len(keyword) > 100:
        return "名称超长", []

    with closing(open_catalog()) as db:
        try:
            rows = search(db, keyword)
        except sqlite3.OperationalError as exc:
            # 仅把预期的语法错误转成教学提示，其他故障要让测试发现。
            if "syntax error" not in str(exc).lower():
                raise
            return "查询语法错误", []
    return (f"匹配 {len(rows)} 件" if rows else "无匹配"), rows


def create_app(role, search, describe=None):
    app = Flask(__name__)

    @app.get("/")
    def exercise():
        key = request.args.get("case", "quote")
        if key not in CASES:
            abort(400)
        _, keyword = CASES[key]
        try:
            status, rows = evaluate(keyword, search)
        except NotImplementedError as task:
            status, rows = f"{task} 待实现", []

        explanation = None
        if describe is not None:
            try:
                explanation = describe(keyword)
            except NotImplementedError as task:
                explanation = f"{task} 待实现"
        return render_template(
            "exercise.html", role=role, cases=CASES, selected=key, keyword=keyword,
            products=PRODUCTS, status=status, rows=rows, explanation=explanation,
        )

    return app
