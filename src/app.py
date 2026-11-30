from getpass import getpass
from zxcvbn import zxcvbn

password_strengths = ["Very Weak", "Weak", "Ok", "Strong", "Very Strong"]
#array for mapping numerical score to text representation of strength

def analyze_password(password):
    result = zxcvbn(password)
    score = result['score']
    print(f"Password strength: {password_strengths[score]}, ({score}/4)")
    print(f"Estimated time to crack: {result['crack_times_display']['offline_slow_hashing_1e4_per_second']}")
    #offline slow hashing is a realistic scenario for password cracking, for example if there's a data leak.
 
    print("\nDetected patterns:")
    for item in result['sequence']:
        pattern = item['pattern']
        token = item['token']
        if pattern == 'dictionary':
            print(f"  * '{token}' --> dictionary word ('{item['matched_word']}' in {item['dictionary_name']})")
        else:
            print(f"  * '{token}' --> {pattern}")
    print("\n")

    warnings = result['feedback']['warning'];
    if warnings:
        print(f"Warning: {warnings}")

    suggestions = result['feedback']['suggestions']
    if suggestions:
        print("Suggestions:")
        for suggestion in suggestions:
            print(f"  * {suggestion}")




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
            analyze_password(getpass("Enter your password: "))
        elif choice == "2":
            print("Generate")
        elif choice == "3":
            print("Thank you for using the password security auditor!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()