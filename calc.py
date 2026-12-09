"""计算器核心模块。

提供加法、减法、乘法、除法和幂运算五个运算函数，并带一个简单的命令行入口。
"""

from typing import NoReturn

EXIT_FAILURE = 1
MENU_TEXT = "计算器：1) 加法  2) 减法  3) 乘法  4) 除法  5) 幂运算"
VALID_CHOICES = frozenset({"1", "2", "3", "4", "5"})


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


def fail(message: str) -> NoReturn:
    """打印错误信息并以失败退出码结束程序。"""
    print(f"错误: {message}")
    raise SystemExit(EXIT_FAILURE)


def main() -> None:
    """命令行入口：按提示选择运算并输入两个数。"""
    print(MENU_TEXT)
    menu_choice = input("选择 1-5: ").strip()

    if menu_choice not in VALID_CHOICES:
        fail("无效选项")

    try:
        first_number = parse_number(input("输入第一个数: "))
        second_number = parse_number(input("输入第二个数: "))
    except ValueError as error:
        fail(str(error))

    try:
        if menu_choice == "1":
            result = add(first_number, second_number)
        elif menu_choice == "2":
            result = subtract(first_number, second_number)
        elif menu_choice == "3":
            result = multiply(first_number, second_number)
        elif menu_choice == "4":
            result = divide(first_number, second_number)
        else:
            result = power(first_number, second_number)
    except ValueError as error:
        fail(str(error))

    print(f"结果: {result}")


if __name__ == "__main__":
    main()
