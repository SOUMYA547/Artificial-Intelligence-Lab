class Parent:
    def fun1(self):
        print("This is the message from the fun1")


class Child(Parent):
    def fun2(self):
        print("This is the message from the fun2")


class Hybrid(Child):
    def fun3(self):
        print("This is the message from the fun3")


# create object of Hybrid
obj = Hybrid()

obj.fun1()
obj.fun2()
obj.fun3()
