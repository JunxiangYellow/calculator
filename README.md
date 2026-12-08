# Calculator

Python 计算器练习项目，用于实践 GitHub Flow 工作流。

## 计划功能

- 加法 `add(a, b)`
- 乘法 `multiply(a, b)`

## 运行

```powershell
python calc.py
```

## 测试

```powershell
python -m unittest discover -s tests -v
```

## 目录结构

```text
calculator\
├── calc.py                 计算器实现
├── tests\                  单元测试
├── .github\                PR 模板与 CI 工作流
├── docs\                   流程说明
├── .gitignore
└── README.md
```

## 工作流约定（GitHub Flow 简版）

- `main` 始终保持可发布
- 每个任务用短分支：`feature/<issue>-<slug>`、`fix/<issue>-<slug>`
- 合并使用 `merge --no-ff`，保留合并提交
- 发布用附注 tag：`vX.Y.Z`

## 状态

仓库初始化阶段，源码与测试待加入。
