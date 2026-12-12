# 🔐 Python Brute Force PIN Simulator

A simple Python project that demonstrates how a brute-force algorithm works by testing numeric PIN combinations from 1 to 6 digits.

This project is designed for educational purposes to help beginners understand brute-force algorithms and basic cybersecurity concepts.

## 🚀 Features

- Tests numeric PIN combinations.
- Supports PIN lengths from 1 to 6 digits.
- Uses Python's `itertools` module.
- Counts the total number of attempts.
- Measures execution time.
- Runs locally without an internet connection.

## 🛠️ Requirements

- Python 3.x
- Linux / Windows / macOS

## 📥 Installation

Clone this repository:

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

Enter the project directory:

```bash
cd REPOSITORY
```

## ▶️ Usage

Run the Python script:

```bash
python3 bruteforce.py
```

## 📊 PIN Combinations

| PIN Length | Possible Combinations |
|---|---:|
| 1 Digit | 10 |
| 2 Digits | 100 |
| 3 Digits | 1,000 |
| 4 Digits | 10,000 |
| 5 Digits | 100,000 |
| 6 Digits | 1,000,000 |
| **Total** | **1,111,110** |

## ⚙️ How It Works

The program uses Python's `itertools.product()` to generate numeric combinations.

It then compares each generated combination with a predefined test PIN.

When a match is found, the program displays:

- Discovered test PIN
- Total attempts
- Execution time

## 📌 Example Output

```text
========================================
       PYTHON BRUTE FORCE DEMO
========================================

Mencoba kombinasi 1 digit...
Mencoba kombinasi 2 digit...
Mencoba kombinasi 3 digit...
Mencoba kombinasi 4 digit...
Mencoba kombinasi 5 digit...
Mencoba kombinasi 6 digit...

[+] PASSWORD DITEMUKAN!
[+] Password : 123456
[+] Percobaan: 1111110
[+] Waktu    : 0.XXXX detik
```

*Execution time depends on your computer.*

## 🎯 Learning Objectives

- Understanding brute-force algorithms.
- Learning Python loops and iterations.
- Understanding numeric combinations.
- Exploring basic cybersecurity concepts.
- Learning how password length affects search complexity.

## ⚠️ Disclaimer

This project is created strictly for educational purposes.

It only tests a predefined PIN locally inside the Python program. It is not designed to attack accounts, websites, applications, or external systems.

## 👨‍💻 Author

**Farzan Rafa Naufaldi**

Full Stack Developer | IoT Enthusiast | Cyber Scurity 

GitHub: [@zannyukaaa02](https://github.com/zannyukaaa02)
Portofolio (https://portozann.my.id)
