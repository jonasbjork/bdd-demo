# src/calculator.py
class Calculator:
    def add(self, a: float, b: float) -> float:
        #return 0
        return a + b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        #return 0
        return a / b

