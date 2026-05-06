# 5. Vowel or consonant
def vowel_or_consonant():
    char = input("Enter an alphabet: ").lower()
    if char in 'aeiou':
        print(f"{char} is a vowel\n")
    elif char.isalpha():
        print(f"{char} is a consonant\n")
    else:
        print("Please enter a valid alphabet\n")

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