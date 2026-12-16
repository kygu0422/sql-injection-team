"""E 的结果导出接口。运行 python -m tests.export_results。"""

from pathlib import Path

from .test_cases import Observation

# 单行依次为样例编号、B 的观察记录、E 的观察记录。
ResultRow = tuple[str, Observation, Observation]


def collect() -> list[ResultRow]:
    # TODO(E6) 复用 observe 获取五组真实记录。缺少实现时禁止生成实测表。
    raise NotImplementedError("E6")


def render_markdown(rows: list[ResultRow]) -> str:
    # TODO(E7) 设计 Markdown 对照表，标出与预期不同的记录。
    raise NotImplementedError("E7")


def export(destination: Path) -> None:
    # TODO(E8) 将结果写到指定位置，保留 docs/results.md 中的空白模板。
    raise NotImplementedError("E8")


if __name__ == "__main__":
    try:
        export(Path("docs/measured.md"))
    except NotImplementedError as task:
        raise SystemExit(f"{task} 待实现，尚未导出实测结果。") from None
