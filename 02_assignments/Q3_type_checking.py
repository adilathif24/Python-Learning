# Q3 Type Checking

class TypeChecking:
    def __init__(self, a, b, c, d, e):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.e = e

    def result(self):
        values = [self.a, self.b, self.c, self.d, self.e]

        for value in values:
            print(f"Value: {value}, Type: {type(value).__name__}")

checker = TypeChecking(
    1, "2", 12.9, True, {"name": "Syed Adil"}
)

checker.result()
