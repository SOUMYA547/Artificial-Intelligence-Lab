try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if a == 0 or b == 0:
        raise ZeroDivisionError("Zero is not allowed!")

    print("Division:", a / b)

except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)

except ValueError:
    print("Invalid input! Please enter numbers only.")
