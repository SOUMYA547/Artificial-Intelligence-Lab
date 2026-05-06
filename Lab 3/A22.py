class student:
    def fun1(self):
        self.data = input("Enter something: ")
        return self.data

    def message(self):
        print("User entered:", self.data)

# Example
obj = student()
obj.fun1()
obj.message()
