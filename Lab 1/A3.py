# 3. Product of two numbers
def product():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print(f"Product: {num1 * num2}\n")

# Main menu
if __name__ == "__main__":
    while True:
        print("3. Product of two numbers")
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            sum_and_average()
        elif choice == '2':
            square_and_cube()
        elif choice == '3':
            product()
        elif choice == '4':
            second_largest()
        elif choice == '5':
            vowel_or_consonant()
        elif choice == '6':
            break
        else:
            print("Invalid choice!\n")