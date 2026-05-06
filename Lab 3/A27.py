class Test:
    def Hello(self, a):
        print("This function is only having 1 argument")

    def Hello(self, a, b):
        print("This function is having 2 arguments")

t = Test()

# t.Hello(10)     # ❌ ERROR → missing 1 argument
t.Hello(10, 20)   # ✔ Works (because the 2-argument version overwrote the first one)
