class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Name: {self.name}, Salary: {self.salary}"

emp1 = Employee("Kuznetsov", 50000000000000000000000000000)
print(emp1)
