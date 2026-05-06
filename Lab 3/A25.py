class Super:
    def fun1(self):
        print("This is function 1 in the Super class.")
class Modified_Super(Super):

    # overriding fun1()
    def fun1(self):
        print("This is function 1 in the Modified Super class.")

    # new function
    def fun2(self):
        print("This is the 2nd function from the Modified Super class.")
        

# Creating object and calling fun1()
obj = Modified_Super()
obj.fun1()
