# Password Security Auditor

A private, local CLI tool that analyzes how strong a password is, explains its weaknesses, and generates secure passwords and passphrases, all without sending anything over the network.

> **Status:** In development. The project structure and planning are done; core features are being built. See the [Roadmap](#roadmap) for current progress.

---

## The Problem

Passwords protect people's most personal information, but many people still use weak ones and don't know *why* they are weak. I have had cherished video game accounts hacked in the past, and I know how it feels to lose something that a stronger password could have protected. 

We can't just throw AI at the problem like we can for other issues. Passwords are one place where trusting an outside system is a bad idea. This project aims to give users clear, actionable feedback on their password strength **on their own machine**, so the password never leaves their computer.

---

## How It Works

The Password Security Auditor is a command-line application with three parts:

1. **Analyzer** (`password_audit.py`): takes a password and returns a strength score, an estimated crack time, and a list of weaknesses and advice. It combines the `zxcvbn` strength estimator with custom checks (length, character variety, repeated characters).
2. **Generator** (`password_gen.py`): creates random passwords using Python's cryptographically secure `secrets` module. A memorable passphrase generator is planned as a later feature.
3. **CLI** (`app.py`): the user-facing entry point that reads input, calls the analyzer or generator, and prints the results. Passwords are entered with `getpass` so they are not echoed to the screen or saved in shell history.

Everything runs locally. No passwords are stored, logged, or sent to any external service.

![System diagram](docs/architecture_diagram.png)

---

## Tech Stack

| Category | Details |
|---|---|
| Language | Python 3 |
| Libraries | [`zxcvbn`](https://pypi.org/project/zxcvbn/) (password strength estimation) |
| Standard library | `secrets` (secure random generation), `getpass` (hidden password input), `argparse` (command-line interface), `unittest` (testing) |
| External tools / APIs | None |
| Data storage | None. Nothing is saved to disk, and no data leaves the user's machine. |

---

## Project Structure

```
password-security-auditor/
├── src/
│   ├── app.py              # Command-line interface (entry point)
│   ├── password_audit.py   # Password strength analysis and feedback
│   ├── password_gen.py     # Secure password generation
│   └── test_audit.py       # Unit tests
├── docs/                   # System diagram and Eisenhower matrix
├── requirements.txt        # Python dependencies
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

```bash
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the tests**

```bash
cd src
python -m unittest
```

**5. Run the tool**

> The commands below show the planned interface. Core features are still being implemented, so see the [Roadmap](#roadmap) for what currently works.

```bash
cd src

# Analyze a password (you will be prompted; input is hidden)
python app.py analyze

# Generate a random password
python app.py generate --length 20
```

### Example (planned output)

```
$ python app.py analyze
Enter password to analyze: ********

Strength: Weak (1/4)
Estimated time to crack: 3 minutes

Advice:
  - Use at least 12 characters.
  - Add uppercase letters, numbers, and symbols.
  - Avoid common words and predictable patterns.
```

```
$ python app.py generate --length 20
Generated password: q7#Lm!vR2x$Tz9&Kp4Wd
```

*These examples will be replaced with real captured output once the CLI is working.*

---

## Roadmap

**Planning**
- [x] Define the problem and project scope
- [x] Eisenhower matrix and system diagram
- [x] Set up GitHub repository, virtual environment, `.gitignore`, and project structure

**MVP**
- [ ] Password strength analysis (score, crack time, weaknesses)
- [ ] Actionable feedback for improving a password
- [ ] Secure random password generator (`secrets` module)
- [ ] Command-line interface
- [ ] Connect the CLI to the analyzer and generator
- [ ] Error handling (empty input, over-long input, invalid generator settings)
- [ ] Unit tests for the analyzer and generator
- [ ] Final testing and demo video

**Schedule (V2.0+)**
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