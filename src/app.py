from getpass import getpass
from zxcvbn import zxcvbn
import secrets
import string

password_strengths = ["Very Weak", "Weak", "Ok", "Strong", "Very Strong"]
#array for mapping numerical score to text representation of strength
SYMBOLS = "!@#$%^&*()-_=+.?"
max_analysis_length = 72
min_password_length = 12
MIN_GENERATE_LENGTH = 4  # one character from each of the 4 character types
MAX_GENERATE_LENGTH = 128



#PASSWORD ANALYSIS

def analyze_password(password):
    result = zxcvbn(password)
    score = result["score"]
    return {
        "score": score,
        "label": password_strengths[score],
        #offline slow hashing is a realistic scenario for password cracking, for example if there's a data leak.
        "crack_time": result["crack_times_display"]["offline_slow_hashing_1e4_per_second"],
        "patterns": result["sequence"],
        "warning": result["feedback"]["warning"],
        "advice": get_advice(password, result["feedback"]["suggestions"])
    }

def print_analysis(analysis):
    print(f"\nPassword strength: {analysis['label']} ({analysis['score']}/4)")
    print(f"Estimated time to crack: {analysis['crack_time']}")

    print("\nDetected patterns:")
    for item in analysis["patterns"]:
        token = item["token"]
        if item["pattern"] == "dictionary":
            print(f"  * '{token}' --> dictionary word ('{item['matched_word']}' in {item['dictionary_name']})")
        else:
            print(f"  * '{token}' --> {item['pattern']}")

    if analysis["warning"]:
        print(f"\nWarning: {analysis['warning']}")

    if analysis["advice"]:
        print("Advice:")
        for tip in analysis["advice"]:
            print(f"  * {tip}")
    else:
        print("No suggestions. This password looks strong.")


def run_analyze():
    password = getpass("\nEnter your password: ")
    if not password:
        print("Password can't be empty.")
        return
    if len(password) > max_analysis_length:
        print(f"Passwords over {max_analysis_length} characters aren't supported.")
        return
    print_analysis(analyze_password(password))



def get_advice(password, zxcvbn_suggestions):
    advice = []

    #zxcvbn recognizes patterns but doesn't always give amazing advice, so we add our own
    if len(password) < min_password_length:
        advice.append(f"Use at least {min_password_length} characters.")
    if not any(c.islower() for c in password):
        advice.append("Add lowercase letters.")
    if not any(c.isupper() for c in password):
        advice.append("Add uppercase letters.")
    if not any(c.isdigit() for c in password):
        advice.append("Add numbers.")
    if not any(not c.isalnum() for c in password):
        advice.append("Add symbols like ! @ # $.")
    if any(password[i] == password[i + 1] == password[i + 2] for i in range(len(password) - 2)):
        advice.append("Avoid repeating the same character three or more times in a row.")

    advice.extend(zxcvbn_suggestions)

    # dict.fromkeys removes duplicates while keeping the original order
    return list(dict.fromkeys(advice))



# PASSWORD GENERATION

def generate_password(length=16, use_uppercase=True, use_digits=True, use_symbols=True):
    letters = [string.ascii_lowercase]
    if use_uppercase:
        letters.append(string.ascii_uppercase)
    if use_digits:
        letters.append(string.digits)
    if use_symbols:
        letters.append(SYMBOLS)

    if length < len(letters):
        raise ValueError(f"Length must be at least {len(letters)} to include every character type.")

    # One character from each type(lower, upper, numbers, symbols) is guaranteed then the rest is filled randomly.
    chars = []
    for pool in letters:
        chars.append(secrets.choice(pool))
    
    all_chars = "".join(letters)
    #one big string of all character types

    remaining_count = length - len(chars)
    for i in range(remaining_count):
        chars.append(secrets.choice(all_chars))

    # Shuffle so the guaranteed characters aren't always at the start
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)

def askYN(question):
    return input(f"{question} (y/n): ").strip().lower() != "n"

def ask_length():
    while True:
        raw = input("\nPassword length: ").strip()
        if raw.isdigit() and MIN_GENERATE_LENGTH <= int(raw) <= MAX_GENERATE_LENGTH:
            return int(raw)
        print(f"Please enter a whole number between {MIN_GENERATE_LENGTH} and {MAX_GENERATE_LENGTH}.")

def run_generate():
    length = ask_length()
    use_uppercase = askYN("Include uppercase letters in the password?")
    use_digits = askYN("Include numbers in the password?")
    use_symbols = askYN("Include symbols in the password?")
    print(f"\nGenerated password:\n{generate_password(length, use_uppercase, use_digits, use_symbols)}")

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
            run_analyze()
        elif choice == "2":
            run_generate()
        elif choice == "3":
            print("Thank you for using the password security auditor!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()