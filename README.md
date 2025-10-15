# Advanced Calculator - Midterm Project

A command-line calculator built with Python using design patterns, persistent storage, and automated testing.

## What This Does

This calculator runs in your terminal and handles all basic math plus some advanced operations. Everything gets saved automatically, and you can undo/redo calculations. Built this for my Python midterm to practice design patterns and professional development practices.

## Features

- **10 Math Operations**: add, subtract, multiply, divide, power, root, modulus, integer division, percentage, absolute difference
- **History Management**: Tracks all calculations with timestamps
- **Undo/Redo**: Go back or forward through your calculations
- **Auto-Save**: Saves history to CSV files automatically using pandas
- **Error Handling**: Validates inputs and handles errors properly
- **Logging**: Detailed logs of all operations
- **CI/CD**: Automated testing with GitHub Actions
- **Color-Coded Output**: Easy-to-read colored terminal output

## Design Patterns Used

- **Factory Pattern**: Creates different calculation types dynamically
- **Observer Pattern**: Logs and auto-saves when calculations happen  
- **Memento Pattern**: Handles undo/redo functionality
- **Facade Pattern**: Simplifies interface to complex subsystems

## Installation

### Clone the repo
```bash
git clone <your-repo-url>
cd midtermproject
```

### Set up virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Set up environment variables

Create a `.env` file:
```
CALCULATOR_LOG_DIR=logs
CALCULATOR_HISTORY_DIR=history
CALCULATOR_MAX_HISTORY_SIZE=100
CALCULATOR_AUTO_SAVE=true
CALCULATOR_PRECISION=2
CALCULATOR_MAX_INPUT_VALUE=1000000
CALCULATOR_DEFAULT_ENCODING=utf-8
```

## Usage

**Run the calculator:**
```bash
python main.py
```

**Available Commands:**

Operations:
```
add <num1> <num2>       - Addition
subtract <num1> <num2>  - Subtraction
multiply <num1> <num2>  - Multiplication
divide <num1> <num2>    - Division
power <num1> <num2>     - Raise to power
root <num1> <num2>      - Calculate root
modulus <num1> <num2>   - Modulus operation
int_divide <num1> <num2> - Integer division
percent <num1> <num2>   - Percentage
abs_diff <num1> <num2>  - Absolute difference
```

Management:
```
history - Show all calculations
clear   - Clear history
undo    - Undo last calculation
redo    - Redo last undone calculation
save    - Manually save history
load    - Load history from file
help    - Show help menu
exit    - Exit calculator
```

**Example Session:**
```
Calculator> add 5 3
Result: 8.0

Calculator> multiply 4 6
Result: 24.0

Calculator> history
=== Calculation History ===
1. Add: 5.0 Add 3.0 = 8.0
2. Multiply: 4.0 Multiply 6.0 = 24.0

Calculator> undo
Undo successful

Calculator> exit
Goodbye!
```

## Testing

**Run all tests:**
```bash
pytest
```

**Run with coverage:**
```bash
pytest --cov=app --cov-report=term-missing
```

**Current test coverage: 99%**

## Project Structure
```
midtermproject/
├── app/
│   ├── __init__.py
│   ├── calculator.py           # Main calculator class with REPL
│   ├── calculation.py          # Calculation classes & Factory pattern
│   ├── calculator_config.py    # Configuration management
│   ├── calculator_memento.py   # Undo/redo functionality
│   ├── exceptions.py           # Custom exceptions
│   ├── history.py              # History & Observer pattern
│   ├── input_validators.py     # Input validation
│   ├── operations.py           # Math operations
│   └── logger.py               # Logging setup
├── tests/
│   ├── __init__.py
│   ├── test_calculator.py      # Calculator tests
│   ├── test_calculation.py     # Calculation tests
│   ├── test_operations.py      # Operation tests
│   ├── test_history.py         # History tests
│   ├── test_input_validators.py # Validator tests
│   ├── test_config_memento.py  # Config & memento tests
│   └── test_logger.py          # Logger tests
├── .github/
│   └── workflows/
│       └── python-app.yml      # CI/CD pipeline
├── .env                        # Environment variables
├── .gitignore
├── requirements.txt
├── main.py                     # Entry point
└── README.md
```

## Configuration

The app uses environment variables from `.env`:

- `CALCULATOR_LOG_DIR`: Where to save log files (default: logs)
- `CALCULATOR_HISTORY_DIR`: Where to save history files (default: history)
- `CALCULATOR_MAX_HISTORY_SIZE`: Max calculations to keep (default: 100)
- `CALCULATOR_AUTO_SAVE`: Auto-save after each calculation (default: true)
- `CALCULATOR_PRECISION`: Decimal places for results (default: 2)
- `CALCULATOR_MAX_INPUT_VALUE`: Max allowed input (default: 1000000)

## Error Handling

The calculator handles these errors:
- Invalid inputs (non-numeric values)
- Division by zero
- Values exceeding max limits
- Unknown operations
- File I/O errors

## CI/CD Pipeline

GitHub Actions automatically:
- Runs all tests on every push
- Checks test coverage (must be 90%+)
- Generates coverage reports
- Fails the build if tests don't pass

## Technologies Used

- **Python 3.10+**
- **pandas**: Data manipulation and CSV handling
- **python-dotenv**: Environment configuration
- **pytest**: Testing framework
- **pytest-cov**: Coverage reporting
- **colorama**: Colored terminal output

## What I Learned

Building this project taught me:
- How to use design patterns in real applications
- Writing clean, maintainable code
- Implementing comprehensive testing (99% coverage!)
- Setting up automated CI/CD pipelines
- Handling errors properly
- Working with persistent data storage using pandas

## Author

Jailene Agosto

## License

MIT License