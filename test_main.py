import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -3.0)
        self.assertEqual(result, -8.0)
        self.assertEqual(self.calculator.getResult(), -8.0)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5.0, -3.0)
        self.assertEqual(result, 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5.0, 3.0)
        self.assertEqual(result, 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -3.0)
        self.assertEqual(result, -2.0)
        self.assertEqual(self.calculator.getResult(), -2.0)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5.0, -3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5.0, -3.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5.0, -3.0)
        self.assertEqual(result, -15.0)
        self.assertEqual(self.calculator.getResult(), -15.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(10.0, -2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_getResult_returns_current_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_resets_result_to_zero(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui._calculator = self.calculator

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition_multiplication_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output_lines = [
            "\nWelcome to the Python Calculator Application!",
            "\n--- Calculator Menu ---",
            "Current Result: 0.0",
            "1. Addition",
            "2. Subtraction",
            "3. Multiplication",
            "4. Division",
            "5. Clear",
            "6. Exit",
            "Enter your choice (1-6): ",
            "Enter first number: ",
            "Enter second number: ",
            "5.0 + 3.0 = 8.0",
            "\n--- Calculator Menu ---",
            "Current Result: 8.0",
            "1. Addition",
            "2. Subtraction",
            "3. Multiplication",
            "4. Division",
            "5. Clear",
            "6. Exit",
            "Enter your choice (1-6): ",
            "Calculator cleared. Result reset to 0.0",
            "\n--- Calculator Menu ---",
            "Current Result: 0.0",
            "1. Addition",
            "2. Subtraction",
            "3. Multiplication",
            "4. Division",
            "5. Clear",
            "6. Exit",
            "Enter your choice (1-6): ",
            "Enter first number: ",
            "Enter second number: ",
            "5.0 * 3.0 = 15.0",
            "\n--- Calculator Menu ---",
            "Current Result: 15.0",
            "1. Addition",
            "2. Subtraction",
            "3. Multiplication",
            "4. Division",
            "5. Clear",
            "6. Exit",
            "Enter your choice (1-6): ",
            "Exiting application. Goodbye!"
        ]

        actual_output = mock_stdout.getvalue()
        for line in expected_output_lines:
            self.assertIn(line, actual_output)
        self.assertEqual(self.calculator.getResult(), 15.0)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_exit(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("10.0 / 2.0 = 5.0", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['2', '8', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction_exit(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("8.0 - 3.0 = 5.0", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear_exit(self, mock_stdout, mock_input):
        self.calculator.add(5, 5)
        self.ui.start()
        self.assertIn("Calculator cleared. Result reset to 0.0", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_by_zero_in_ui(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculation error: Division by zero is not allowed.", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_menu_choice(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice. Please select a number between 1 and 6.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit_immediately(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Exiting application. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='3.14'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 3.14)

    def test_getNumberInput_invalid_then_valid_input(self):
        with patch('builtins.input', side_effect=['abc', '3.14']):
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 3.14)
                self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()