class Calculator:

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b == 0:
            return "Cannot divide by zero!"
        return a / b

    def execute_command(self, command, a, b):
        if command == "add":
            return self.add(a, b)
        elif command == "sub":
            return self.sub(a, b)
        elif command == "mul":
            return self.mul(a, b)
        elif command == "div":
            return self.div(a, b)
        else:
            return "Invalid command!"
calc = Calculator()

print(calc.execute_command("add", 10, 5))
print(calc.execute_command("sub", 10, 5))
print(calc.execute_command("mul", 10, 5))
print(calc.execute_command("div", 10, 5))
