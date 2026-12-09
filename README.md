# Calculator

[![CI](https://github.com/JunxiangYellow/calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/JunxiangYellow/calculator/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个用于练习 GitHub Flow 的 Python 命令行计算器，支持加、减、乘、除和幂运算。

## 快速开始

要求 Python 3.13 或更高版本。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
calculator
```

也可以不安装，直接在项目根目录运行：

```powershell
.\.venv\Scripts\python -m calculator
```

如果 PowerShell 禁止执行 `Activate.ps1`，直接用上面的 `python -m calculator` 即可。

## 示例

```text
计算器：1) 加法  2) 减法  3) 乘法  4) 除法  5) 幂运算
选择 1-5: 1
输入第一个数: 2
输入第二个数: 3
结果: 5.0
```

## 功能

- 加法 `add(a, b)`
- 减法 `subtract(a, b)`
- 乘法 `multiply(a, b)`
- 除法 `divide(a, b)`，除数为零时抛出 `ValueError`
- 幂运算 `power(a, b)`，0 不能取负次方，负数不能取非整数次方

## 开发

安装项目本身和开发依赖：

```powershell
.\.venv\Scripts\python -m pip install -e . -r requirements-dev.txt
```

运行测试、风格检查与覆盖率：

```powershell
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\ruff check .
.\.venv\Scripts\ruff format --check .
.\.venv\Scripts\coverage run -m unittest discover -s tests
.\.venv\Scripts\coverage report -m --fail-under=95
```

覆盖率门槛为 95%，低于门槛 CI 会失败。配置见 `pyproject.toml`。

## 目录结构

```text
calculator\
├── calculator\
│   ├── __init__.py       对外导出五个运算函数
│   ├── __main__.py       支持 python -m calculator
│   ├── cli.py            命令行交互、输入解析与错误处理
│   └── core.py           加、减、乘、除、幂运算
├── tests\
│   ├── test_cli.py       命令行与输入解析测试
│   └── test_core.py      运算函数测试
├── .github\
│   ├── workflows\        CI 工作流
│   ├── ISSUE_TEMPLATE\   Issue 模板
│   ├── dependabot.yml    依赖自动更新
│   └── pull_request_template.md  PR（Pull Request，合并请求）模板
├── LICENSE               MIT 许可证
├── SECURITY.md           安全策略与漏洞报告方式
├── pyproject.toml        项目元数据、ruff 与 coverage 配置
├── requirements-dev.txt  开发依赖
├── CONTRIBUTING.md       贡献指南
├── .gitignore
└── README.md
```

## 质量与 CI

- 32 个单元测试，当前覆盖率 100%，门槛 95%
- `ruff check` 与 `ruff format --check`
- Linux 的 `test` 和 Windows 的 `test-windows` 双平台 CI
- Dependabot 每周检查 pip 与 GitHub Actions 依赖

## 工作流约定（GitHub Flow 简版）

- `main` 始终保持可发布
- 每个任务用短分支：`feature/<issue>-<slug>`、`fix/<issue>-<slug>`、`chore/<issue>-<slug>`、`refactor/<issue>-<slug>`
- 合并使用 `merge --no-ff`，保留合并提交
- 发布用附注 tag：`vX.Y.Z`

## 限制

- 只支持两个数的一次运算，不支持表达式解析、历史记录、内存或单位换算。
- `nan` 和 `inf` 目前会被 `float()` 接受，输入校验尚未拦截，后续单独修复。

## 贡献

分支命名、提交信息、PR 与发布流程详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 安全

安全问题请不要开公开 Issue，按 [SECURITY.md](SECURITY.md) 私密报告。

## License

本项目使用 [MIT License](LICENSE)。
