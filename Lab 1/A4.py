# 4. Second largest among three numbers
def second_largest():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))
    numbers = sorted([num1, num2, num3])
    print(f"Second largest: {numbers[1]}\n")

# Main menu
if __name__ == "__main__":
    while True:
        print("1. Sum & Average of 5 numbers")
        print("2. Square & Cube of a number")
        print("3. Product of two numbers")
        print("4. Second largest among three numbers")
        print("5. Vowel or Consonant")
        print("6. Exit")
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