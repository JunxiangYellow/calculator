# 贡献指南

本文件说明本地开发、分支命名、提交信息与 Pull Request（PR，合并请求）流程。目标是让每次变更都可测试、可回溯。

## 环境要求

- Python 3.13 或更高版本
- Git
- 可选：GitHub CLI（`gh`），用于创建 PR 和查看 CI 状态

## 本地开发

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
```

运行程序：

```powershell
.\.venv\Scripts\python calc.py
```

## 分支命名

`main` 受分支保护，禁止直接推送，所有改动都通过短分支和 PR 合入。

| 类型 | 命名格式 | 示例 |
| --- | --- | --- |
| 新功能 | `feature/<issue>-<slug>` | `feature/12-sqrt` |
| 缺陷修复 | `fix/<issue>-<slug>` | `fix/15-divide-zero` |
| 文档 | `docs/<slug>` | `docs/collaboration` |
| 工程/工具链 | `chore/<slug>` | `chore/quality-tooling` |

没有关联 Issue 时可以省略 `<issue>`，例如 `feature/sqrt`。

## 提交信息

使用约定式提交（Conventional Commits），格式为 `<type>: <描述>`：

- `feat`：新功能
- `fix`：缺陷修复
- `docs`：文档
- `test`：测试
- `chore`：工程配置或依赖
- `ci`：持续集成（Continuous Integration，CI）配置
- `refactor`：不改变行为的重构

示例：

```text
feat: 添加平方根运算
fix: 修正除数为零时的错误提示
docs: 补充贡献指南
```

描述使用中文，一句话说清改动，不加句号。

## 提交前检查

```powershell
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\ruff check .
.\.venv\Scripts\ruff format --check .
.\.venv\Scripts\coverage run -m unittest discover -s tests
.\.venv\Scripts\coverage report -m
```

覆盖率门槛为 95%，低于门槛 CI 会失败。

## Pull Request 流程

1. 同步主分支并创建短分支：

   ```powershell
   git switch main
   git pull --ff-only
   git switch -c feature/<issue>-<slug>
   ```

2. 完成改动并按提交信息规范提交。
3. 推送分支：

   ```powershell
   git push -u origin feature/<issue>-<slug>
   ```

4. 创建 PR，填写模板中的变更内容、关联 Issue 与测试结果。
5. 等待 `test` 检查通过，再合并。
6. 合并后清理：

   ```powershell
   git switch main
   git pull --ff-only
   git branch -d feature/<issue>-<slug>
   git fetch --prune
   ```

## 发布

- 使用附注 tag：`git tag -a vX.Y.Z -m "vX.Y.Z 说明"`
- 推送 tag：`git push origin vX.Y.Z`
- 在 GitHub 基于 tag 创建 Release，附主要变更与合并列表

## 代码风格

- 遵循 `pyproject.toml` 中的 ruff 配置，行长上限 100
- 公共函数写类型标注与中文文档字符串
- 用户可见的错误信息使用中文，并以 `错误:` 开头
