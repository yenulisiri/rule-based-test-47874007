class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self._result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self._result = a + b
        print(f"Operation: {a} + {b} = {self._result}")
        return self._result
    def subtract(self, a: float, b: float) -> float:
        self._result = a - b
        print(f"Operation: {a} - {b} = {self._result}")
        return self._result
    def multiply(self, a: float, b: float) -> float:
        self._result = a * b
        print(f"Operation: {a} * {b} = {self._result}")
        return self._result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Cannot divide by zero.")
            raise ValueError("Division by zero is not allowed.")
        self._result = a / b
        print(f"Operation: {a} / {b} = {self._result}")
        return self._result
    def getResult(self) -> float:
        return self._result
    def clear(self) -> None:
        self._result = 0.0
        print("Calculator cleared. Result reset to 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses 1=None):
        self.calculator = calculator
        self.uses 1 = uses 1
    def __init__(self):
        self._calculator = Calculator()
        print("CalculatorUI initialized.")
    def start(self) -> None:
        print("\\nWelcome to the Python Calculator Application!")
        while True:
            self.showMenu() # FR-007: Displays the menu and current result.
            choice = input("Enter your choice (1-6): ").strip() # FR-008: Handles user menu selection.
            if choice == '6':
                print("Exiting application. Goodbye!") # FR-010: Handles termination gracefully.
                break
            elif choice == '5':
                self._calculator.clear() # Calls Calculator's clear method (FR-006).
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice) # FR-009: Executes selected arithmetic operations.
            else:
                print("Invalid choice. Please select a number between 1 and 6.") # FR-008: Handles invalid menu entries.
            print("-" * 30) # Separator for better console readability.
    def showMenu(self) -> None:
        print("\\n--- Calculator Menu ---")
        print(f"Current Result: {self._calculator.getResult()}") # Displays current result (FR-005).
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Clear")
        print("6. Exit")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.") # Usability: Clear error messages.
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        operator = ""
        result = None
        try:
            if choice == '1':
                operator = "+"
                result = self._calculator.add(num1, num2) # FR-001
            elif choice == '2':
                operator = "-"
                result = self._calculator.subtract(num1, num2) # FR-002
            elif choice == '3':
                operator = "*"
                result = self._calculator.multiply(num1, num2) # FR-003
            elif choice == '4':
                operator = "/"
                result = self._calculator.divide(num1, num2) # FR-004
            if result is not None:
                print(f"{num1} {operator} {num2} = {result}") # FR-009: Displays result in 'num1 operator num2 = result' format.
        except ValueError as e:
            print(f"Calculation error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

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

