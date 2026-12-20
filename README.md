# SQL 注入攻击与防御策略 · 五人小组练习仓库

[小组网站](https://kygu0422.github.io/sql-injection-team/) · [A 的报告与开场 PPT](docs/A/) · [B 的任务单](docs/B.md) · [E 的任务单](docs/E.md) · [实验记录模板](docs/results.md)

**先跑通页面，再各自补全接口。** 两版共用同一批虚构商品、固定样例和页面。初次启动时，未实现的功能显示任务编号。请先写下自己的预测，运行后再填实测栏。

| 谁 | 基础任务 | 扩展与交付 |
|---|---|---|
| [B](docs/B.md) | [B1 原版查询](demo/app_vuln.py) | B2 查询过程说明、B3 页面展示、第 2 章、P3–4 和录屏 |
| [E](docs/E.md) | [E1 修复版查询](demo/app_safe.py) | [E2–E5 自动化测试](tests/test_cases.py)、[E6–E8 结果导出](tests/export_results.py)、第 5、6 章和 P9–10 |

A 统稿并负责第 1、3 章。C 和 D 分别负责 Sony Pictures 与 MOVEit 的案例分析。D 负责两案对照。全员提前 3 天交初稿。

> B 部分（原版查询、查询过程说明、页面展示与实验记录）由 **黄圆博** 负责。

## 第一次运行

在仓库根目录使用 Python 3.11 或更新版本。用 `python3 -m venv .venv` 创建环境，Windows 可使用 `py -m venv .venv`。

macOS 或 Linux 使用 `source .venv/bin/activate`，Windows PowerShell 使用 `.\.venv\Scripts\Activate.ps1`。激活后运行以下命令。

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

公共页面检查应通过，E 的三个测试起初显示为 **skipped**。每完成一个测试就替换对应的占位语句。所有跳过项都消失后，再核对五组实验记录。

分别在两个已激活环境的终端启动页面。点击右上角可切换到另一版的同一样例。

| 本地命令 | 页面 |
|---|---|
| `python demo/app_vuln.py` | [B 原版](http://127.0.0.1:5101/) |
| `python demo/app_safe.py` | [E 修复版](http://127.0.0.1:5102/) |

## B 部分实现：原版查询与过程展示

B 部分用于展示 SQL 注入的成因，代码故意保留字符串拼接，不应把这里改成参数化查询。修复版由 E 在 [`demo/app_safe.py`](demo/app_safe.py) 中实现。

### 代码说明

- [`demo/app_vuln.py`](demo/app_vuln.py)
  - `search(db, keyword)`：从内存商品库读取并按名称精确查询，返回 `(id, name, price)` 列表。
  - `_query_for(keyword)`：拼接原版 SQL；输入会直接进入 SQL 文本，供注入演示使用。
  - `describe_query(keyword)`：给页面提供过程说明，区分为空输入、超长输入、含单引号输入和普通输入。
- [`demo/templates/exercise.html`](demo/templates/exercise.html)
  - B 版页面在同一屏展示输入、查询过程说明、实际状态和命中商品；无匹配和匹配成功会显示不同说明。
- [`payloads.md`](payloads.md)：五组固定样例的预测、选择理由、录屏文件名、日期和图 2-1 图注。

### 五组样例的实测结果

| 样例 | 输入 | 状态 | 商品编号 |
|---|---|---|---|
| normal | Notebook | 匹配 1 件 | 101 |
| quote | O'Reilly Guide | 查询语法错误 | — |
| missing | Pencil | 无匹配 | — |
| empty | 空字符串 | 请填写名称 | 未执行查询 |
| long | 101 个 X | 名称超长 | 未执行查询 |

预测与实测五组一致。`quote` 与 `missing` 都没有商品行，但前者查询失败，后者查询成功且结果为空，因此验证时需要同时核对状态、数量和商品编号。当前 B 版只演示查询语法异常与公共输入校验，不代表已经演示全部六类注入技术或证明数据泄露。

实验材料：

- [附录 A：样例预测单](payloads.md)
- [附录 B：实验记录模板](docs/results.md)
- 本部分的五组实测结果见上表；修复版对照待 E 完成后补入。

B 部分页面检查：

```bash
python -m unittest discover -s tests -v
```

公共页面测试通过；E 的 E3–E5 测试保持 skipped，待 E 完成后补齐。

## 接口约定

- [seed.py](demo/seed.py) 提供商品和五个固定样例。[web.py](demo/web.py) 负责路由、共享校验与页面状态。两人都从 `search(db, keyword)` 开始，按名称精确匹配，返回由编号、名称和价格组成的商品行列表。
- 先在 [附录 A](payloads.md) 写下预测，再由两人共同核对[附录 B](docs/results.md)。实验只在本机内存库运行。GitHub Pages 展示任务和材料。
- B 建议使用 `b/query-view` 分支，E 使用 `e/result-export`。各自提交 Pull Request，互审接口后交给 A 合并。案例和商品编号如需改动，先在组内同步。

## 完成条件

搜 `TODO(B` 或 `TODO(E` 找到自己的任务。每人提交自己写的代码、两页幻灯片和章节内容。B 附录屏，E 附五组实测及原始输出。持续集成通过只代表已启用的检查通过。
