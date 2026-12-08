"""计算器核心模块。

提供加法、减法、乘法、除法和幂运算五个运算函数，并带一个简单的命令行入口。
"""


def add(a: float, b: float) -> float:
    """返回 a 与 b 的和。"""
    return a + b


def subtract(a: float, b: float) -> float:
    """返回 a 与 b 的差。"""
    return a - b


def multiply(a: float, b: float) -> float:
    """返回 a 与 b 的积。"""
    return a * b


def divide(a: float, b: float) -> float:
    """返回 a 除以 b 的商；除数为零时抛出 ValueError。"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


def power(a: float, b: float) -> float:
    """返回 a 的 b 次方；0 的 0 次方按 Python 约定返回 1。"""
    if a == 0 and b < 0:
        raise ValueError("0 不能取负次方")
    if a < 0 and not float(b).is_integer():
        raise ValueError("负数不能取非整数次方")
    try:
        return a**b
    except OverflowError:
        raise ValueError("结果超出浮点范围") from None


def parse_number(text: str) -> float:
    """把输入文本转成浮点数；非法输入抛出 ValueError。"""
    try:
        return float(text)
    except ValueError:
        raise ValueError("请输入有效数字") from None


def main() -> None:
    """命令行入口：按提示选择运算并输入两个数。"""
    print("计算器：1) 加法  2) 减法  3) 乘法  4) 除法  5) 幂运算")
    choice = input("选择 1-5: ").strip()

    if choice not in {"1", "2", "3", "4", "5"}:
        raise SystemExit("无效选项")

    try:
        a = parse_number(input("输入第一个数: "))
        b = parse_number(input("输入第二个数: "))
    except ValueError as error:
        print(f"错误: {error}")
        raise SystemExit(1) from None

    try:
        if choice == "1":
            result = add(a, b)
        elif choice == "2":
            result = subtract(a, b)
        elif choice == "3":
            result = multiply(a, b)
        elif choice == "4":
            result = divide(a, b)
        else:
            result = power(a, b)
    except ValueError as error:
        print(f"错误: {error}")
        raise SystemExit(1) from None

    print(f"结果: {result}")


if __name__ == "__main__":
    main()
