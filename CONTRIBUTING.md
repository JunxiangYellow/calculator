# 贡献指南

本文件说明本地开发、Issue 流程、分支命名、提交信息与 Pull Request（PR，合并请求）流程。目标是让每次变更都可测试、可回溯。

## 环境要求

- Python 3.13 或更高版本
- Git
- 可选：GitHub CLI（`gh`），用于创建 PR 和查看 CI 状态

## 本地开发

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e . -r requirements-dev.txt
```

运行程序：

```powershell
.\.venv\Scripts\python -m calculator
```

## Issue 流程

Issue 记录“为什么做、做什么、怎样算完成”；PR 记录“具体怎么改”。

### 什么时候开 Issue

- 缺陷、新功能、工程/文档任务：先开 Issue
- 需要多个 commit、跨天或跨版本：必须开 Issue
- 单 commit 的文案、配置小改动：可以直接提 PR，在描述里说明背景
- 安全漏洞不要开公开 Issue，按 [SECURITY.md](SECURITY.md) 私密报告

### 标题与模板

- `[Bug] ...`、`[Feature] ...`、`[Task] ...`
- Bug 模板：问题描述、复现步骤、期望行为、验收标准、环境
- Feature 模板：需求背景、期望方案、备选方案、验收标准
- Task 模板：任务类型、背景、目标、验收标准、范围外

标题要具体到能判断，例如 `[Bug] 输入 nan 时结果显示 nan`，不要写“有问题”。

### 标签与里程碑

- 类型：`bug`、`enhancement`、`documentation`、`chore`
- 可选：`priority: high/medium/low`、`area: core/cli/ci`
- 计划内的 Issue 挂 `vX.Y.Z` 里程碑，并指派一个负责人

### Definition of Ready（就绪标准）

- [ ] 标题具体
- [ ] 背景或复现步骤清楚
- [ ] 验收标准可验证
- [ ] 范围外明确
- [ ] 优先级、里程碑、负责人至少确定一项

### Definition of Done（完成标准）

- [ ] Issue 的验收标准逐条满足
- [ ] 测试、ruff、覆盖率检查通过
- [ ] PR 描述写 `Closes #N`
- [ ] 相关文档已更新
- [ ] 合并后 main 的 CI 通过，Issue 已关闭

### 关联与关闭

- PR 描述写 `Closes #N`，合并到 main 后自动关闭
- 只完成一部分写 `Refs #N`，不要提前关闭
- 决定不做时写清原因后关闭；重复 Issue 关闭并链接原 Issue

## 分支命名

`main` 受分支保护，禁止直接推送，所有改动都通过短分支和 PR 合入。

| 类型 | 命名格式 | 示例 |
| --- | --- | --- |
| 新功能 | `feature/<issue>-<slug>` | `feature/12-sqrt` |
| 缺陷修复 | `fix/<issue>-<slug>` | `fix/15-divide-zero` |
| 文档 | `docs/<slug>` | `docs/collaboration` |
| 工程/工具链 | `chore/<slug>` | `chore/quality-tooling` |
| 重构 | `refactor/<issue>-<slug>` | `refactor/16-package-structure` |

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

覆盖率门槛为 95%，低于门槛 CI 会失败。CI 同时运行 Linux 的 `test` 和 Windows 的 `test-windows`，两个检查都必须通过。Dependabot 每周检查 pip 与 GitHub Actions 依赖。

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
5. 等待 `test` 与 `test-windows` 检查通过；若分支落后 `main`，先更新分支再合并。
6. 合并前逐条核对 Issue 的验收标准。
7. 合并后清理：

   ```powershell
   git switch main
   git pull --ff-only
   git branch -d feature/<issue>-<slug>
   git fetch --prune
   ```

## 发布

- 使用附注 tag：`git tag -a vX.Y.Z -m "vX.Y.Z 说明"`
- 推送 tag：`git push origin vX.Y.Z`
- 在 GitHub 基于 tag 创建 Release，可用 `--generate-notes` 自动汇总 PR
- 发布 tag 受 repository ruleset 保护：`refs/tags/v*` 禁止删除和更新

## 代码风格

- 遵循 `pyproject.toml` 中的 ruff 配置，行长上限 100
- 公共函数写类型标注与中文文档字符串
- 用户可见的错误信息使用中文，并以 `错误:` 开头
