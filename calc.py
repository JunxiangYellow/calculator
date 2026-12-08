"""计算器核心模块。

提供加法和乘法两个运算函数，并带一个简单的命令行入口。
"""


def add(a: float, b: float) -> float:
    """返回 a 与 b 的和。"""
    return a + b


def multiply(a: float, b: float) -> float:
    """返回 a 与 b 的积。"""
    return a * b


def main() -> None:
    """命令行入口：按提示选择运算并输入两个数。"""
    print("计算器：1) 加法  2) 乘法")
    choice = input("选择 1 或 2: ").strip()
    a = float(input("输入第一个数: "))
    b = float(input("输入第二个数: "))

    if choice == "1":
        result = add(a, b)
    elif choice == "2":
        result = multiply(a, b)
    else:
        raise SystemExit("无效选项")

    print(f"结果: {result}")


if __name__ == "__main__":
    main()
