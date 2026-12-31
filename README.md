# 🔐 Password Strength Checker

### A Python-Based Cybersecurity Utility for Password Strength Assessment

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Category](https://img.shields.io/badge/Category-Cybersecurity-red)
![Interface](https://img.shields.io/badge/Interface-Command%20Line-lightgrey)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-green)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)

## 📌 Project Overview

**Password Strength Checker** is a lightweight, Python-based cybersecurity utility designed to evaluate password strength through multiple validation criteria.

The application analyses password characteristics, identifies common security weaknesses, detects repeated character patterns, and provides actionable recommendations to help users create stronger passwords.

Built using Python's standard libraries, the project demonstrates practical programming concepts, regular expression processing, input handling, conditional logic, and foundational cybersecurity principles.

The primary objective is to develop a simple yet extensible password assessment tool that can evolve into a more comprehensive password security application.

## 🎯 Project Objectives

- Evaluate password strength using multiple validation criteria.
- Identify weak password characteristics.
- Encourage the use of longer and more complex passwords.
- Provide meaningful feedback for improving password security.
- Apply Python programming concepts to a practical cybersecurity problem.
- Establish a foundation for future security-oriented enhancements.

## ✨ Key Features

### 1. Password Length Validation
Checks password length and evaluates whether it meets the minimum and recommended length thresholds.

### 2. Character Diversity Analysis
Identifies the presence of:
- Uppercase letters (A–Z)
- Lowercase letters (a–z)
- Numeric characters (0–9)
- Special characters (!, @, #, $, etc.)

### 3. Common Password Detection
Identifies selected commonly used passwords that may expose users to predictable password choices.

### 4. Repeated Character Detection
Detects excessive consecutive character repetition and applies a score reduction.

### 5. Strength Classification
Classifies passwords into three categories:

| Score | Classification |
|---|---|
| 0–2 | Weak |
| 3–4 | Medium |
| 5–6 | Strong |

### 6. Security Recommendations
Provides feedback to help users improve password characteristics and address detected weaknesses.

### 7. Hidden Password Input
Uses Python's `getpass` module to prevent password characters from being displayed during terminal input.

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core application development |
| re | Regular expression-based validation |
| getpass | Hidden terminal password input |
| string | Python string utilities |
| Git | Version control |
| GitHub | Source code management |

**Dependencies:** The application uses Python standard library modules and does not require third-party packages.

## 📂 Project Structure

```text
Password-Strength-Checker/
│
├── password_checker.py
├── README.md
└── screenshots/
    └── (Optional project screenshots)
```

## 🚀 Getting Started

### Prerequisites

- Python 3 installed on your system.
- Git installed (required for cloning the repository).
- Windows, Linux, or another Python-compatible operating system.

### Step 1: Clone the Repository

```bash
git clone https://github.com/satya7608/Password-Strength-Checker.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Password-Strength-Checker
```

### Step 3: Run the Application

**Linux / RHEL 10:**

```bash
python3 password_checker.py
```

**Windows:**

```bash
python password_checker.py
```

## 💻 Application Workflow

The application follows this sequence:

1. Accepts password input through the terminal.
2. Evaluates password length.
3. Checks character diversity.
4. Identifies selected common passwords.
5. Detects excessive repeated characters.
6. Calculates the validation score.
7. Assigns a password strength category.
8. Displays suggestions for improvement when applicable.

## 📊 Example Output

```text
=============================================
       PASSWORD STRENGTH CHECKER
=============================================

Enter your password: ********

Password Analysis
---------------------------------------------
Strength : STRONG
Score    : 6/6

Excellent! Your password meets the checks.
=============================================
```

*Example output for an illustrative password. Actual results depend on the input and validation rules.*

## 🧠 Technical Concepts Demonstrated

This project provides practical experience with:

- Python functions and modular programming.
- Conditional statements and logical operations.
- Regular expressions and pattern matching.
- String manipulation.
- Lists and iterative processing.
- Secure terminal input handling.
- Basic password security assessment.
- Git-based source code management.

## 🔮 Future Development Roadmap

The following features are planned for future releases. They are not part of the current implementation.

### Version 2.0 – Advanced Password Analysis
- Password generation using secure randomization.
- Password entropy estimation.
- Expanded common-password detection.
- Improved password pattern analysis.
- More detailed security recommendations.

### Version 3.0 – Graphical User Interface
- Interactive desktop interface using Tkinter.
- Real-time password strength indicators.
- Visual validation feedback.
- Improved user experience and accessibility.

### Version 4.0 – Advanced Security Integration
- Privacy-preserving breached-password checking.
- Expanded password dictionary analysis.
- Advanced security assessment.
- Automated validation and testing.
- Improved reporting capabilities.

### Long-Term Vision

The long-term goal is to transform this command-line utility into a more comprehensive password security assessment application, combining Python development, secure programming practices, and practical cybersecurity concepts.

## 🔒 Security Considerations

- Password input is hidden using `getpass`.
- The current implementation does not intentionally save passwords to files or transmit them over a network.
- Password strength classification is based on predefined validation rules.
- A strong classification does not guarantee resistance to password attacks.
- The current implementation does not check password exposure in known data breaches.
- Users should avoid reusing passwords across multiple services.

**Security note:** This project is an educational password assessment utility, not a complete authentication or password management system.

## 🎓 Learning Outcomes

Developing this project helped strengthen my understanding of:

- Practical Python programming.
- Regular expressions and string validation.
- Cybersecurity fundamentals.
- Password security principles.
- Problem-solving and logical thinking.
- Building and documenting real-world programming projects.
- Maintaining code through Git and GitHub.

## 👨‍💻 Author

**Satyaprasad Mohanty**

Computer Science and Engineering Graduate | Python | Linux | Networking | Cybersecurity Fundamentals

GitHub: [@satya7608](https://github.com/satya7608)

Project Repository: [Password Strength Checker](https://github.com/satya7608/Password-Strength-Checker)

## 🤝 Contributions

Suggestions, improvements, and constructive feedback are welcome.

Contributions can help improve the project's functionality, usability, code quality, and security practices.

## 📜 License

No license has currently been specified. Please check the repository for licensing information before redistributing or modifying this project.

---

**Built with Python | Developed for Practical Learning | Focused on Cybersecurity**
