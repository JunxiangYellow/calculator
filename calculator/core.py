"""计算器的算术运算。"""

type Number = int | float


def add(a: Number, b: Number) -> Number:
    """返回 a 与 b 的和。"""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """返回 a 与 b 的差。"""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """返回 a 与 b 的积。"""
    return a * b


def divide(a: Number, b: Number) -> float:
    """返回 a 除以 b 的商；除数为零时抛出 ValueError。"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


def power(a: Number, b: Number) -> Number:
    """返回 a 的 b 次方；0 的 0 次方按 Python 约定返回 1。"""
    if a == 0 and b < 0:
        raise ValueError("0 不能取负次方")
    if a < 0 and not float(b).is_integer():
        raise ValueError("负数不能取非整数次方")
    try:
        return a**b
    except OverflowError:
        raise ValueError("结果超出浮点范围") from None
