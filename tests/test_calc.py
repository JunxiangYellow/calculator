"""calc 模块的单元测试。"""

import sys
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

# 把项目根目录加入模块搜索路径，保证从任意目录运行都能导入 calc
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from calc import add, divide, main, multiply, parse_number, power, subtract


class TestAdd(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-2, -3), -5)

    def test_mixed_sign(self):
        self.assertEqual(add(-2, 5), 3)

    def test_float(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=7)


class TestSubtract(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_negative(self):
        self.assertEqual(subtract(-5, -3), -2)

    def test_float(self):
        self.assertAlmostEqual(subtract(0.3, 0.1), 0.2, places=7)


class TestMultiply(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(multiply(4, 5), 20)

    def test_negative(self):
        self.assertEqual(multiply(-4, 5), -20)

    def test_zero(self):
        self.assertEqual(multiply(7, 0), 0)

    def test_float(self):
        self.assertAlmostEqual(multiply(0.5, 4), 2.0, places=7)


class TestDivide(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(divide(10, 2), 5)

    def test_negative(self):
        self.assertEqual(divide(-10, 2), -5)

    def test_float(self):
        self.assertAlmostEqual(divide(1, 4), 0.25, places=7)

    def test_divide_by_zero(self):
        with self.assertRaisesRegex(ValueError, "除数不能为零"):
            divide(1, 0)


class TestPower(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(power(2, 3), 8)

    def test_negative_exponent(self):
        self.assertAlmostEqual(power(2, -1), 0.5, places=7)

    def test_zero_exponent(self):
        self.assertEqual(power(5, 0), 1)

    def test_zero_base_zero_exponent(self):
        self.assertEqual(power(0, 0), 1)

    def test_float_exponent(self):
        self.assertAlmostEqual(power(4, 0.5), 2.0, places=7)

    def test_negative_base_integer_exponent(self):
        self.assertEqual(power(-2, 3), -8)

    def test_zero_base_negative_exponent(self):
        with self.assertRaisesRegex(ValueError, "0 不能取负次方"):
            power(0, -1)

    def test_negative_base_float_exponent(self):
        with self.assertRaisesRegex(ValueError, "负数不能取非整数次方"):
            power(-4, 0.5)

    def test_overflow(self):
        with self.assertRaisesRegex(ValueError, "结果超出浮点范围"):
            power(10.0, 1000)


class TestParseNumber(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_number("3.14"), 3.14)

    def test_invalid(self):
        with self.assertRaisesRegex(ValueError, "请输入有效数字"):
            parse_number("abc")


class TestMain(unittest.TestCase):
    def run_main(self, inputs):
        """跑一次 main，返回 (退出码, 标准输出)。正常结束时退出码为 None。"""
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", output):
            try:
                main()
            except SystemExit as exc:
                return exc.code, output.getvalue()
        return None, output.getvalue()

    def test_add_flow(self):
        code, output = self.run_main(["1", "2", "3"])
        self.assertIsNone(code)
        self.assertIn("结果: 5.0", output)

    def test_all_operations(self):
        cases = [
            ("2", "5", "3", "结果: 2.0"),
            ("3", "4", "5", "结果: 20.0"),
            ("5", "2", "10", "结果: 1024.0"),
        ]
        for choice, a, b, expected in cases:
            with self.subTest(choice=choice):
                code, output = self.run_main([choice, a, b])
                self.assertIsNone(code)
                self.assertIn(expected, output)

    def test_invalid_choice(self):
        code, output = self.run_main(["9"])
        self.assertEqual(code, 1)
        self.assertIn("错误: 无效选项", output)

    def test_invalid_number(self):
        code, output = self.run_main(["1", "abc", "3"])
        self.assertEqual(code, 1)
        self.assertIn("错误: 请输入有效数字", output)

    def test_divide_by_zero(self):
        code, output = self.run_main(["4", "1", "0"])
        self.assertEqual(code, 1)
        self.assertIn("错误: 除数不能为零", output)

    def test_power_error(self):
        code, output = self.run_main(["5", "0", "-1"])
        self.assertEqual(code, 1)
        self.assertIn("错误: 0 不能取负次方", output)


if __name__ == "__main__":
    unittest.main()
