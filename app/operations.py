"""Mathematical operations for calculator"""

class Operation:
    """Collection of mathematical operations"""
    
    @staticmethod
    def add(a, b):
        """Addition: a + b"""
        return a + b
    
    @staticmethod
    def subtract(a, b):
        """Subtraction: a - b"""
        return a - b
    
    @staticmethod
    def multiply(a, b):
        """Multiplication: a * b"""
        return a * b
    
    @staticmethod
    def divide(a, b):
        """Division: a / b"""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    
    @staticmethod
    def power(base, exponent):
        """Power: base ^ exponent"""
        return base ** exponent
    
    @staticmethod
    def root(number, n):
        """Nth root of number"""
        if number < 0 and n % 2 == 0:
            raise ValueError("Cannot take even root of negative number")
        return number ** (1 / n)
    
    @staticmethod
    def modulus(a, b):
        """Modulus: a % b"""
        if b == 0:
            raise ZeroDivisionError("Cannot perform modulus with zero")
        return a % b
    
    @staticmethod
    def int_divide(a, b):
        """Integer division: a // b"""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a // b
    
    @staticmethod
    def percent(part, whole):
        """Percentage: (part / whole) * 100"""
        if whole == 0:
            raise ZeroDivisionError("Cannot calculate percentage with zero denominator")
        return (part / whole) * 100
    
    @staticmethod
    def abs_diff(a, b):
        """Absolute difference: |a - b|"""
        return abs(a - b)