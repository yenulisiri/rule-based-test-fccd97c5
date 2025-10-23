class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses 1=None):
        self.calculator = calculator
        self.uses 1 = uses 1
    def __init__(self) -> None:
        self.calculator = Calculator()
    def start(self) -> None:
        print("--- Welcome to the Simple Calculator! ---")
        running = True
        while running:
            self.showMenu() # FR-007: Display menu and current result
            choice = input("Enter your choice (1-6): ").strip() # FR-008: Handle user menu selection
            if choice == '6':
                print("Exiting application. Goodbye!") # FR-010: Gracefully exit with goodbye message
                running = False
            elif choice in ['1', '2', '3', '4', '5']:
                self.performCalculation(choice) # FR-009: Execute selected operations
            else:
                print("Invalid choice. Please enter a number between 1 and 6.") # FR-008: Handle invalid entries
            if running: # Only print separator if not exiting
                print("\\n" + "="*40 + "\\n") # Usability: Separator for readability
    def showMenu(self) -> None:
        print("\\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult()}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.") # Usability: Clear and informative error messages
    def performCalculation(self, choice: str) -> None:
        if choice == '5':
            self.calculator.clear() # FR-006: Clear calculator state
            print("Calculator state cleared to 0.0.") # Usability: Immediate feedback
            return
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        operator_symbol = ""
        calculated_result = None
        try:
            if choice == '1':
                operator_symbol = "+"
                calculated_result = self.calculator.add(num1, num2) # FR-001
            elif choice == '2':
                operator_symbol = "-"
                calculated_result = self.calculator.subtract(num1, num2) # FR-002
            elif choice == '3':
                operator_symbol = "*"
                calculated_result = self.calculator.multiply(num1, num2) # FR-003
            elif choice == '4':
                operator_symbol = "/"
                calculated_result = self.calculator.divide(num1, num2) # FR-004
            if calculated_result is not None:
                print(f"{num1} {operator_symbol} {num2} = {calculated_result}")
        except ValueError as e:
            print(f"Error: {e}") # Reliability: Handle all input errors gracefully, Usability: Clear error messages
        except Exception as e:
            print(f"An unexpected error occurred: {e}") # Reliability: Catch other unexpected errors
        finally:
            pass # Reliability: System shall continue operation after handling errors (handled by the while loop in start())

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

