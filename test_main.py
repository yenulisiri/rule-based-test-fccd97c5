import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys

from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.5, 3.2)
        self.assertEqual(result, 8.7)
        self.assertEqual(self.calculator.getResult(), 8.7)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-10.5, 7.0)
        self.assertEqual(result, -3.5)
        self.assertEqual(self.calculator.getResult(), -3.5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(100.5, 25.0)
        self.assertEqual(result, 75.5)
        self.assertEqual(self.calculator.getResult(), 75.5)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-50.0, -100.5)
        self.assertEqual(result, 50.5)
        self.assertEqual(self.calculator.getResult(), 50.5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(10.5, 2.0)
        self.assertEqual(result, 21.0)
        self.assertEqual(self.calculator.getResult(), 21.0)

    def test_multiply_negative_and_zero(self):
        result = self.calculator.multiply(-5.5, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-7.5, 2.5)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.getResult(), -3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.held, sys.stdout = sys.stdout, StringIO() #Redirect output to StringIO

    def tearDown(self):
        sys.stdout = self.held

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    def test_add_operation(self, mock_input):
        self.ui.start()
        expected_output = "5.0 + 3.0 = 8.0"
        self.assertIn(expected_output, sys.stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 8.0)

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    def test_subtract_operation(self, mock_input):
        self.ui.start()
        expected_output = "10.0 - 5.0 = 5.0"
        self.assertIn(expected_output, sys.stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['3', '4', '2.5', '6'])
    def test_multiply_operation(self, mock_input):
        self.ui.start()
        expected_output = "4.0 * 2.5 = 10.0"
        self.assertIn(expected_output, sys.stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 10.0)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    def test_divide_operation(self, mock_input):
        self.ui.start()
        expected_output = "10.0 / 2.0 = 5.0"
        self.assertIn(expected_output, sys.stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    def test_divide_by_zero_error_handling(self, mock_input):
        self.ui.start()
        expected_output = "Error: Cannot divide by zero."
        self.assertIn(expected_output, sys.stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    def test_clear_operation(self, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['invalid', '6'])
    def test_invalid_menu_choice(self, mock_input):
        self.ui.start()
        expected_output = "Invalid choice. Please enter a number between 1 and 6."
        self.assertIn(expected_output, sys.stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    def test_invalid_number_input(self, mock_input):
        self.ui.start()
        expected_output = "Invalid input. Please enter a valid floating-point number."
        self.assertIn(expected_output, sys.stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    def test_exit_message(self, mock_input):
        self.ui.start()
        expected_output = "Exiting application. Goodbye!"
        self.assertIn(expected_output, sys.stdout.getvalue())

    @patch('builtins.input', side_effect=['1','5','3','2','10','5','3','4','4','10','2','5','6'])
    def test_multiple_operations(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("10.0 - 5.0 = 5.0", output)
        self.assertIn("10.0 / 2.0 = 5.0", output)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['1','5','3','1','5','3','6'])
    def test_usability_after_each_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("8.0 + 3.0 = 11.0", output) #test that the operation adds to the previous calculation

    @patch('builtins.input', side_effect=['1', '5.123456789', '3.987654321', '6'])
    def test_floating_point_precision(self, mock_input):
        self.ui.start()
        expected_output = "5.123456789 + 3.987654321 = 9.11111111"
        self.assertIn(expected_output, sys.stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 9.11111111)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    def test_welcome_message(self, mock_input):
        self.ui.start()
        expected_output = "--- Welcome to the Simple Calculator! ---"
        self.assertIn(expected_output, sys.stdout.getvalue())

if __name__ == '__main__':
    unittest.main()