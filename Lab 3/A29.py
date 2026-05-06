class Encapsulation:

    def __init__(self):
        self.originalValue = 10   # initialized in constructor

    def Value(self):
        return self.originalValue

    def setValue(self, newValue):
        self.originalValue = newValue
obj = Encapsulation()
print(obj.Value())        # 10

obj.setValue(50)
print(obj.Value())        # 50
