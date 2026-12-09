"""calculator.cli 的单元测试。"""

import unittest
from io import StringIO
from unittest.mock import patch

from calculator.cli import main, parse_number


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
