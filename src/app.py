def print_menu():
    print("\n")
    print("1. Analyze your password")
    print("2. Generate a secure password")
    print("3. Exit")


def main():
    while True:
        print_menu()
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print("Analyze")
        elif choice == "2":
            print("Generate")
        elif choice == "3":
            print("Thank you for using the password security auditor!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()