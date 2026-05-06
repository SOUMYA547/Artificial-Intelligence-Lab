class A:
    def __init__(self):
        self.name = "Soumya"
        self.age = 21

    def details(self):
        return self.name


class B:
    def __init__(self):
        self.name = "Mahapatra"
        self.id = 101

    def details(self):
        return self.name


class C(A, B):
    def __init__(self):
        super().__init__()   # calls A's constructor first (MRO)

    def get_details(self):
        return self.name


# create object of class C
obj = C()
print(obj.get_details())
