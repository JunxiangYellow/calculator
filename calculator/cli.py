"""命令行入口。"""

from typing import NoReturn

from .core import add, divide, multiply, power, subtract

EXIT_FAILURE = 1
MENU_TEXT = "计算器：1) 加法  2) 减法  3) 乘法  4) 除法  5) 幂运算"
VALID_CHOICES = frozenset({"1", "2", "3", "4", "5"})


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
    """按提示选择运算并输入两个数，打印结果。"""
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
