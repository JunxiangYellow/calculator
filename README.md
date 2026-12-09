# Calculator

[![CI](https://github.com/JunxiangYellow/calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/JunxiangYellow/calculator/actions/workflows/ci.yml)

Python 计算器练习项目，用于实践 GitHub Flow 工作流。

## 功能

- 加法 `add(a, b)`
- 减法 `subtract(a, b)`
- 乘法 `multiply(a, b)`
- 除法 `divide(a, b)`，除数为零时抛出 `ValueError`
- 幂运算 `power(a, b)`，0 不能取负次方，负数不能取非整数次方

## 运行

```powershell
python calc.py
```

按提示选择 1-5：

```text
1) 加法  2) 减法  3) 乘法  4) 除法  5) 幂运算
```

## 测试与质量检查

安装开发依赖（建议使用虚拟环境）：

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
```

运行测试、风格检查与覆盖率：

```powershell
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\ruff check .
.\.venv\Scripts\ruff format --check .
.\.venv\Scripts\coverage run -m unittest discover -s tests
.\.venv\Scripts\coverage report -m
```

覆盖率门槛为 95%，低于门槛 CI 会失败。配置见 `pyproject.toml`。

## 目录结构

```text
calculator\
├── calc.py                       计算器实现
├── tests\                        单元测试
├── .github\
│   ├── workflows\                CI 工作流
│   ├── ISSUE_TEMPLATE\           Issue 模板
│   ├── dependabot.yml            依赖自动更新
│   └── pull_request_template.md  PR（Pull Request，合并请求）模板
├── pyproject.toml                ruff 与 coverage 配置
├── requirements-dev.txt          开发依赖
├── CONTRIBUTING.md               贡献指南
├── .gitignore
└── README.md
```

## 工作流约定（GitHub Flow 简版）

- `main` 始终保持可发布
- 每个任务用短分支：`feature/<issue>-<slug>`、`fix/<issue>-<slug>`
- 合并使用 `merge --no-ff`，保留合并提交
- 发布用附注 tag：`vX.Y.Z`

## 贡献

分支命名、提交信息、PR 与发布流程详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 状态

已实现加减乘除和幂运算五个运算，含 32 个单元测试、ruff 风格检查、覆盖率门槛与 Linux/Windows 双平台 CI（Continuous Integration，持续集成）。
