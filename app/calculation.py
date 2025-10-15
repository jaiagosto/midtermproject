"""Calculation classes using Factory pattern"""

from abc import ABC, abstractmethod
from datetime import datetime
from app.operations import Operation
from app.exceptions import OperationError

class Calculation(ABC):
    """Abstract base class for calculations"""
    
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.timestamp = datetime.now()
        self.result = None
    
    @abstractmethod
    def execute(self):
        """Execute the calculation"""
        pass
    
    def __str__(self):
        op_name = self.__class__.__name__.replace('Calculation', '')
        return f"{op_name}: {self.a} {op_name} {self.b} = {self.result}"

class AddCalculation(Calculation):
    """Addition calculation"""
    def execute(self):
        self.result = Operation.add(self.a, self.b)
        return self.result

class SubtractCalculation(Calculation):
    """Subtraction calculation"""
    def execute(self):
        self.result = Operation.subtract(self.a, self.b)
        return self.result

class MultiplyCalculation(Calculation):
    """Multiplication calculation"""
    def execute(self):
        self.result = Operation.multiply(self.a, self.b)
        return self.result

class DivideCalculation(Calculation):
    """Division calculation"""
    def execute(self):
        self.result = Operation.divide(self.a, self.b)
        return self.result

class PowerCalculation(Calculation):
    """Power calculation"""
    def execute(self):
        self.result = Operation.power(self.a, self.b)
        return self.result

class RootCalculation(Calculation):
    """Root calculation"""
    def execute(self):
        self.result = Operation.root(self.a, self.b)
        return self.result

class ModulusCalculation(Calculation):
    """Modulus calculation"""
    def execute(self):
        self.result = Operation.modulus(self.a, self.b)
        return self.result

class IntDivideCalculation(Calculation):
    """Integer division calculation"""
    def execute(self):
        self.result = Operation.int_divide(self.a, self.b)
        return self.result

class PercentCalculation(Calculation):
    """Percentage calculation"""
    def execute(self):
        self.result = Operation.percent(self.a, self.b)
        return self.result

class AbsDiffCalculation(Calculation):
    """Absolute difference calculation"""
    def execute(self):
        self.result = Operation.abs_diff(self.a, self.b)
        return self.result

class CalculationFactory:
    """Factory for creating calculation instances"""
    
    _operations = {
        'add': AddCalculation,
        'subtract': SubtractCalculation,
        'multiply': MultiplyCalculation,
        'divide': DivideCalculation,
        'power': PowerCalculation,
        'root': RootCalculation,
        'modulus': ModulusCalculation,
        'int_divide': IntDivideCalculation,
        'percent': PercentCalculation,
        'abs_diff': AbsDiffCalculation,
    }
    
    @classmethod
    def create_calculation(cls, operation, a, b):
        """Create calculation instance based on operation type"""
        if operation not in cls._operations:
            raise OperationError(f"Unknown operation: {operation}")
        
        calc_class = cls._operations[operation]
        return calc_class(a, b)
    
    @classmethod
    def get_operations(cls):
        """Get list of available operations"""
        return list(cls._operations.keys())