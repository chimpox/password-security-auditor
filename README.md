# Password Security Auditor

A private, local command-line tool that analyzes how strong a password is, explains its weaknesses, gives advice for improving it, and generates secure random passwords, all without sending anything over the network.

---

## The Problem

Passwords protect people's most personal information, but many people still use weak ones and don't know *why* they are weak. I have had cherished video game accounts hacked in the past, and I know how it feels to lose something that a stronger password could have protected.

We can't just throw AI at the problem like we can for other issues. Passwords are one place where trusting an outside system is a bad idea. This project aims to give users clear, actionable feedback on their password strength **on their own machine**, so the password never leaves their computer.

---

## How It Works

The Password Security Auditor is a single Python program (`src/app.py`) with an interactive menu. It has two main features:

1. **Analyze a password:** The password is read with `getpass`, so it is not shown on screen or saved in shell history. It is scored with the `zxcvbn` strength estimator, which returns a score from 0 to 4, an estimated crack time, and the weak patterns it detected (dictionary words, sequences, repeats, and so on). On top of that, custom checks for length, missing character types, and repeated characters are merged with zxcvbn's suggestions into one deduplicated list of advice.
2. **Generate a secure password:** Random passwords are created with Python's cryptographically secure `secrets` module. The user chooses the length and whether to include uppercase letters, numbers, and symbols. At least one character from each selected type is guaranteed.

Everything runs locally. No passwords are stored, logged, or sent to any external service.

![System diagram](docs/architecture_diagram.png)

---

## Tech Stack

| Category | Details |
|---|---|
| Language | Python 3 |
| Libraries | [`zxcvbn`](https://pypi.org/project/zxcvbn/) (password strength estimation) |
| Standard library | `secrets` (secure random generation), `getpass` (hidden password input), `string`, `unittest` (testing) |
| External tools / APIs | None |
| Data storage | None. Nothing is saved to disk, and no data leaves the user's machine. |

---

## Project Structure

```
password-security-auditor/
├── src/
│   ├── app.py                          # Main program: analysis, generation, and the menu
│   └── test_audit.py                   # Unit tests
├── docs/
│   ├── architecture_diagram.png        # System diagram shown above
│   ├── architecture_diagram.drawio     # Editable source of the diagram
│   └── CS193 - Eisenhower Matrix.pdf   # Project planning
├── requirements.txt                    # Python dependencies
├── .gitignore
└── README.md
```

---

## Setup

These steps assume Python 3.8+ and Git are installed.

**1. Clone the repository**

```bash
git clone https://github.com/chimpox/password-security-auditor.git
cd password-security-auditor
```

**2. Create and activate a virtual environment**

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (Command Prompt):

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the program**

From the project root:

```bash
python3 src/app.py
```

Or from inside the `src` folder:

```bash
cd src
python3 app.py
```

(On Windows, use `python` instead of `python3`.)

**5. Run the tests**

From the project root:

```bash
python3 -m unittest discover -s src -v
```

Or from inside the `src` folder:

```bash
python3 -m unittest -v
```

---

## Usage and Examples

When the program starts, it shows a menu:

```
1. Analyze your password
2. Generate a secure password
3. Exit

Choose an option:
```

- **Option 1:** Enter a password (nothing is displayed as you type, which is intentional). Passwords must be between 1 and 72 characters.
- **Option 2:** Enter a length (4 to 128), then answer y/n for uppercase letters, numbers, and symbols.
- **Option 3:** Exit the program. Ctrl+C also exits cleanly.

### Example: analyzing a password

```
Choose an option: 1

Enter your password:

Password strength: Very Weak (0/4)
Estimated time to crack: less than a second

Detected patterns:
  * 'password' --> dictionary word ('password' in passwords)
  * '123' --> sequence

Advice:
  * Add uppercase letters.
  * Add symbols like ! @ # $.
  * This is similar to a commonly used password.
```

### Example: generating a password

```
Choose an option: 2

Password length: 16
Include uppercase letters in the password? (y/n): y
Include numbers in the password? (y/n): y
Include symbols in the password? (y/n): y

Generated password:
v8$Kq2!mZ7#pL4@x
```

---

## What Changed From the Plan

- **Interface:** I originally planned separate analysis and generation modules with command-line subcommands. The final version is a single `app.py` with an interactive menu, which is simpler for a new user to run.
- **Actionable advice moved to the Schedule feature:** The MVP shows the score, crack time, detected patterns, and zxcvbn's own suggestions. The custom advice checks were built afterward on a feature branch (`feature/actionable-advice`) and merged into `main`. They replaced the passphrase generator as the Schedule feature I completed.

---

## Roadmap

**Planning**
- [x] Define the problem and project scope
- [x] Eisenhower matrix and system diagram
- [x] Set up GitHub repository, virtual environment, `.gitignore`, and project structure

**MVP**
- [x] Password strength analysis (score, crack time, detected patterns)
- [x] Secure random password generator (`secrets` module)
- [x] Interactive menu connecting both features
- [x] Error handling (empty input, over-long input, invalid generator settings, Ctrl+C)
- [x] Unit tests for the analyzer and generator
- [x] Final testing
- [x] Demo video

**Schedule (V2.0+)**
- [x] Actionable advice combining custom checks with zxcvbn's suggestions *(completed on a feature branch and merged)*
- [ ] Passphrase generator for memorable word combinations
- [ ] Batch analysis of multiple passwords
- [ ] Expanded test suite with a larger set of test cases

**Cut from scope**
- Password manager with autofill
- Cloud synchronization
- Custom AI model for password analysis

---

## Demo

Video walkthrough: *coming soon*