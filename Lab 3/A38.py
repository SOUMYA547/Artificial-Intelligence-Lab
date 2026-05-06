class parent_Class:
    num = 10   # global/class variable

class child_Class(parent_Class):
    pass

# create object
obj = child_Class()
print(obj.num)
