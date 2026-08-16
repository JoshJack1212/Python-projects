import unittest
from unittest.mock import patch
from io import StringIO
import ast
import inspect

import student


class TestBasicPython(unittest.TestCase):

    # ---------------------------------------
    # QUESTION 1
    # print()
    # ---------------------------------------

    def test_01_welcome(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            student.welcome()

        result = output.getvalue().strip()

        self.assertEqual(
            result,
            "Welcome to Python",
            "Your program must display exactly: Welcome to Python"
        )

    # ---------------------------------------
    # QUESTION 2
    # input() + print()
    # ---------------------------------------

    def test_02_greet_user(self):
        with patch("builtins.input", return_value="Thabo"):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.greet_user()

        result = output.getvalue()

        self.assertIn(
            "Thabo",
            result,
            "Your output should contain the name entered by the user."
        )

        self.assertIn(
            "Hello",
            result,
            "Your program should greet the user."
        )

    # ---------------------------------------
    # QUESTION 3
    # Addition
    # ---------------------------------------

    def test_03_add_numbers(self):
        user_inputs = ["12", "8"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.add_numbers()

        result = output.getvalue()

        self.assertIn(
            "20",
            result,
            "12 + 8 should produce 20."
        )

    def test_04_add_numbers_different_values(self):
        user_inputs = ["50", "17"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.add_numbers()

        result = output.getvalue()

        self.assertIn(
            "67",
            result,
            "Your program should work with different numbers."
        )

    # ---------------------------------------
    # QUESTION 4
    # Subtraction / floats
    # ---------------------------------------

    def test_05_calculate_change(self):
        user_inputs = ["37.50", "50"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.calculate_change()

        result = output.getvalue()

        self.assertIn(
            "12.5",
            result,
            "The change from R50 after spending R37.50 is R12.50."
        )

    def test_06_calculate_change_different_values(self):
        user_inputs = ["14.25", "20"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.calculate_change()

        result = output.getvalue()

        self.assertIn(
            "5.75",
            result,
            "Your calculation must work with decimal numbers."
        )

    # ---------------------------------------
    # QUESTION 5
    # // and %
    # ---------------------------------------

    def test_07_share_sweets(self):
        user_inputs = ["137", "12"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.share_sweets()

        result = output.getvalue()

        self.assertIn("11", result)
        self.assertIn("5", result)

    def test_08_share_sweets_different_values(self):
        user_inputs = ["52", "5"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.share_sweets()

        result = output.getvalue()

        self.assertIn("10", result)
        self.assertIn("2", result)

    # ---------------------------------------
    # QUESTION 6
    # exponent **
    # ---------------------------------------

    def test_09_square_area(self):
        with patch("builtins.input", return_value="6"):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.square_area()

        result = output.getvalue()

        self.assertIn("36", result)

    def test_10_square_area_uses_power_operator(self):
        source = inspect.getsource(student.square_area)
        tree = ast.parse(source)

        has_power = any(
            isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Pow)
            for node in ast.walk(tree)
        )

        self.assertTrue(
            has_power,
            "You must use the ** operator in square_area()."
        )

    # ---------------------------------------
    # QUESTION 7
    # FOR LOOP
    # ---------------------------------------

    def test_11_multiplication_table_output(self):
        with patch("builtins.input", return_value="7"):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.multiplication_table()

        result = output.getvalue()

        expected_answers = [
            "7", "14", "21", "28", "35",
            "42", "49", "56", "63", "70"
        ]

        for answer in expected_answers:
            self.assertIn(answer, result)

    def test_12_multiplication_table_uses_for(self):
        source = inspect.getsource(student.multiplication_table)
        tree = ast.parse(source)

        has_for = any(
            isinstance(node, ast.For)
            for node in ast.walk(tree)
        )

        self.assertTrue(
            has_for,
            "You must use a FOR loop for the multiplication table."
        )

    def test_13_multiplication_table_not_hardcoded(self):
        with patch("builtins.input", return_value="9"):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.multiplication_table()

        result = output.getvalue()

        self.assertIn("90", result)

    # ---------------------------------------
    # QUESTION 8
    # WHILE LOOP
    # ---------------------------------------

    def test_14_password_check(self):
        attempts = [
            "hello",
            "1234",
            "wrong",
            "python123"
        ]

        with patch("builtins.input", side_effect=attempts):
            with patch("sys.stdout", new_callable=StringIO) as output:
                student.password_check()

        result = output.getvalue().lower()

        self.assertIn(
            "access",
            result,
            "The program should indicate that access is granted."
        )

    def test_15_password_uses_while(self):
        source = inspect.getsource(student.password_check)
        tree = ast.parse(source)

        has_while = any(
            isinstance(node, ast.While)
            for node in ast.walk(tree)
        )

        self.assertTrue(
            has_while,
            "You must use a WHILE loop for the password question."
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)