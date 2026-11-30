# Santander Academy

A small collection of Python practice scripts: a greeting program, a command-line calculator, a FizzBuzz checker, and a word counter.

## Requirements

- Python 3.8 or later (the standard library only; no extra packages)

## Installation

Clone this repository and move into the project folder:

```bash
git clone <repository-url>
cd Cursor_santander_academy
```

Optional: create and activate a virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

There is nothing to install with `pip`. You can run the scripts with `python` (or `python3`) from the paths below.

## Usage

### Greeting

Prints a greeting, then the numbers 0 through 4.

```bash
python greeting.py
```

### Calculator

Interactive calculator. Enter an operation, then two numbers. Repeat until you type `exit`.

```bash
python simple_calculator/calculator.py
```

Operations:

| Input | Meaning |
| --- | --- |
| `addition` | Add the two numbers |
| `sustraction` | Subtract the second number from the first |
| `multiplication` | Multiply the two numbers |
| `division` | Divide the first number by the second |
| `exit` | Quit the program |

Division by zero is rejected with an error message. Unknown operations print `Invalid operation, try again`.

Example:

```text
Enter an operation (addition,sustraction,multiplication,division) or exit: addition
Enter the first number: 4
Enter the second number: 2
The result is 6.0
```

### FizzBuzz

Asks for an integer and prints `Fizz` (multiple of 3), `Buzz` (multiple of 5), `FizzBuzz` (multiple of both), or the number itself.

```bash
python simple_calculator/FizzBuzz/fizzbuzz.py
```

Example:

```text
Type the number you want to check:
15
FizzBuzz
```

### Word counter

Asks for a path to a text file, prints the total word count, then the 10 most frequent words (case-insensitive).

```bash
python word_counter/counter.py
```

When prompted, you can use the sample file in this repo:

```text
Enter the path to a text file: word_counter/Counter.txt
```

If the file does not exist, the program prints an error and exits.

## Project layout

```text
.
├── LICENSE
├── greeting.py
├── simple_calculator/
│   ├── calculator.py
│   └── FizzBuzz/
│       └── fizzbuzz.py
└── word_counter/
    ├── counter.py
    └── Counter.txt
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for the full text.
