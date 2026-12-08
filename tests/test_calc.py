"""calc 模块的单元测试。"""

import sys
import unittest
from pathlib import Path

# 把项目根目录加入模块搜索路径，保证从任意目录运行都能导入 calc
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from calc import add, divide, multiply, subtract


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


if __name__ == "__main__":
    unittest.main()
