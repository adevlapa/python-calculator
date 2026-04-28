class Calculator:
    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, base: float, exp: float) -> float:
        return base ** exp

    def sqrt(self, n: float) -> float:
        if n < 0:
            raise ValueError("Cannot take square root of a negative number")
        return n ** 0.5
