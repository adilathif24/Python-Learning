# Q2 Calculator

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def addition(self):
        return self.a + self.b

    def subtraction(self):
        return self.a - self.b

    def multiplication(self):
        return self.a * self.b

    def division(self):
        if self.b == 0:
            return "Cannot divide by zero"
        return self.a / self.b

    def result(self):
        return (
            f"Addition: {self.addition()}\n"
            f"Subtraction: {self.subtraction()}\n"
            f"Multiplication: {self.multiplication()}\n"
            f"Division: {self.division()}"
        )

cal = Calculator(2, 42)
print(cal.result())
