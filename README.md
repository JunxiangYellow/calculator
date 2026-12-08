# Calculator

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

## 测试

```powershell
python -m unittest discover -s tests -v
```

## 目录结构

```text
calculator\
├── calc.py                 计算器实现
├── tests\                  单元测试
├── .github\                CI 工作流
├── .gitignore
└── README.md
```

## 工作流约定（GitHub Flow 简版）

- `main` 始终保持可发布
- 每个任务用短分支：`feature/<issue>-<slug>`、`fix/<issue>-<slug>`
- 合并使用 `merge --no-ff`，保留合并提交
- 发布用附注 tag：`vX.Y.Z`

## 状态

已实现加减乘除和幂运算五个运算，含 26 个单元测试与 GitHub Actions CI。
