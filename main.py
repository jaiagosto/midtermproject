"""Entry point for calculator application"""

from app.calculator import Calculator

def main():
    """Run calculator"""
    calc = Calculator()
    calc.repl()

if __name__ == '__main__':
    main()