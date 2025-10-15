"""Unit tests for calculation module"""

import pytest
from app.calculation import (
    CalculationFactory, AddCalculation, SubtractCalculation,
    MultiplyCalculation, DivideCalculation, PowerCalculation
)
from app.exceptions import OperationError

class TestCalculationFactory:
    """Test calculation factory"""
    
    def test_create_add_calculation(self):
        """Test creating addition calculation"""
        calc = CalculationFactory.create_calculation('add', 5, 3)
        assert isinstance(calc, AddCalculation)
        assert calc.execute() == 8
    
    def test_create_subtract_calculation(self):
        """Test creating subtraction calculation"""
        calc = CalculationFactory.create_calculation('subtract', 5, 3)
        assert isinstance(calc, SubtractCalculation)
        assert calc.execute() == 2
    
    def test_create_multiply_calculation(self):
        """Test creating multiplication calculation"""
        calc = CalculationFactory.create_calculation('multiply', 5, 3)
        assert isinstance(calc, MultiplyCalculation)
        assert calc.execute() == 15
    
    def test_create_divide_calculation(self):
        """Test creating division calculation"""
        calc = CalculationFactory.create_calculation('divide', 6, 3)
        assert isinstance(calc, DivideCalculation)
        assert calc.execute() == 2
    
    def test_create_power_calculation(self):
        """Test creating power calculation"""
        calc = CalculationFactory.create_calculation('power', 2, 3)
        assert isinstance(calc, PowerCalculation)
        assert calc.execute() == 8
    
    def test_invalid_operation(self):
        """Test creating invalid operation raises error"""
        with pytest.raises(OperationError):
            CalculationFactory.create_calculation('invalid', 5, 3)
    
    def test_get_operations(self):
        """Test getting list of operations"""
        ops = CalculationFactory.get_operations()
        assert 'add' in ops
        assert 'subtract' in ops
        assert 'power' in ops
        assert len(ops) == 10

class TestCalculations:
    """Test individual calculation classes"""
    
    @pytest.mark.parametrize("operation,a,b,expected", [
        ('add', 5, 3, 8),
        ('subtract', 5, 3, 2),
        ('multiply', 5, 3, 15),
        ('divide', 6, 3, 2),
        ('power', 2, 3, 8),
        ('modulus', 10, 3, 1),
        ('int_divide', 10, 3, 3),
        ('percent', 50, 200, 25),
        ('abs_diff', 5, 3, 2),
    ])
    def test_calculations(self, operation, a, b, expected):
        """Parameterized test for multiple operations"""
        calc = CalculationFactory.create_calculation(operation, a, b)
        result = calc.execute()
        assert result == expected
    
    def test_calculation_string_representation(self):
        """Test string representation of calculation"""
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        assert '5' in str(calc)
        assert '3' in str(calc)
        assert '8' in str(calc)

    def test_calculation_timestamp(self):
        """Test calculation has timestamp"""
        calc = CalculationFactory.create_calculation('add', 5, 3)
        assert calc.timestamp is not None
    
    def test_root_calculation(self):
        """Test root calculation"""
        calc = CalculationFactory.create_calculation('root', 8, 3)
        result = calc.execute()
        assert result == 2

    def test_calculation_before_execute(self):
        """Test calculation result is None before execute"""
        calc = CalculationFactory.create_calculation('add', 5, 3)
        assert calc.result is None
        calc.execute()
        assert calc.result == 8