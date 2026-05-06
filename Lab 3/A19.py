class AgeTooSmallError(Exception):
    pass

def check_age(age):
    if age < 18:
        raise AgeTooSmallError("Age is too small! Must be 18 or above.")
    else:
        print("Age is valid.")

# Example
try:
    check_age(15)
except AgeTooSmallError as e:
    print("Custom Exception:", e)
