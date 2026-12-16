# SQL 注入攻击与防御策略

[小组网站](https://kygu0422.github.io/sql-injection-team/) · [B 的第 2 章与讲稿](docs/B.md) · [E 的第 5、6 章与讲稿](docs/E.md) · [五组实测](docs/results.md)

**同一本书，为什么一种查询会报错，另一种能查到？** 两个 Flask 页面使用同一份 SQLite 商品数据。B 让大家看见字符串拼接的问题，E 保留合法的单引号，用参数绑定查回 102 号商品。

| B · 原版 | E · 修复版 |
|---|---|
| ![原版显示查询语法错误](docs/images/B.png) | ![修复版只返回编号 102](docs/images/E.png) |

## 先找到自己要交的内容

| 成员 | 主笔与上台页码 | 交接给谁 |
|---|---|---|
| A | 摘要、第 1、3 章，P1–2 | 发统一模板，收齐六章后统稿 |
| [B](docs/B.md) | 第 2 章，P3–4，负责[原版](demo/app_vuln.py)与[固定用例](payloads.md) | 提前 5 天交 E，提前 2 天完成演示录屏 |
| C | 第 4.1 节，P5–6，Sony Pictures | 和 D 互审案例数字、来源 |
| D | 第 4.2、4.3 节，P7–8，MOVEit 与两案对照 | 提前 2 天把对照表交给 A |
| [E](docs/E.md) | 第 5、6 章，P9–10，负责[修复版](demo/app_safe.py)与[测试](tests/test_cases.py) | 提前 4 天交脚本，提前 2 天交实验表和截图 |

所有人提前 3 天交章节初稿。A 可以直接引用[实测记录](docs/results.md)，录屏时按 [B 的分镜](docs/B.md)操作。

## 在电脑上跑通实验

使用 Python 3.11 或更新版本。在仓库根目录创建环境。Windows 可用 `py` 代替第一条命令中的 `python3`。

```bash
python3 -m venv .venv
```

macOS 或 Linux 使用 `source .venv/bin/activate`，Windows PowerShell 使用 `.\.venv\Scripts\Activate.ps1`。激活后运行以下命令。

```bash
python -m pip install -r requirements.txt
python -m tests.test_cases
```

测试无需启动服务器。看到四项测试通过并打印五行对照结果，就可以开始演示。需要核对三件商品时，运行 `python demo/seed.py`。

| 在两个终端中分别激活同一环境 | 浏览器地址 |
|---|---|
| `python demo/app_vuln.py` | [B 原版](http://127.0.0.1:5101/) |
| `python demo/app_safe.py` | [E 修复版](http://127.0.0.1:5102/) |

打开 B，依次点“普通名称”“含单引号”，再点右上角“用修复版查看同一用例”。如果切换失败，检查另一个终端是否已启动。演示结束，在两个终端分别按 Ctrl+C。

## 修改位置

- [demo/seed.py](demo/seed.py) 定义 3 件商品和 5 组固定输入。[demo/web.py](demo/web.py) 负责共同校验和查询流程，[模板](demo/templates/exercise.html) 负责展示。
- 两个版本各自的 `search` 函数是代码对照重点。请求只选择已知样例，查询使用本机内存库，关闭后不留下数据。
- [index.html](index.html) 是 GitHub Pages 的静态手册。线上展示实测记录，本地运行 Flask。改动实验后重新跑测试，同步更新报告表格与页面。
- [GitHub Actions](https://github.com/kygu0422/sql-injection-team/actions) 在推送和提交合并请求时自动运行测试。协作时建议分别使用 `b/chapter-2` 与 `e/validation` 分支，修改共同数据前先互相核对。
