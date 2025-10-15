"""Custom exceptions for calculator application"""

class CalculatorError(Exception):
    """Base exception for calculator errors"""
    pass
class OperationError(CalculatorError):
    """Raised when operation fails"""
    pass
class ValidationError(CalculatorError):
    """Raised when input validation fails"""
    pass

class HistoryError(CalculatorError):
    """Raised when history operations fail"""
    pass
