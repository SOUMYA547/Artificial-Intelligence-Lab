# 2. Square and cube of a number
def square_and_cube():
    num = float(input("Enter a number: "))
    print(f"Square: {num**2}")
    print(f"Cube: {num**3}\n")

# Main menu
if __name__ == "__main__":
    while True:
        print("2. Square & Cube of a number")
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