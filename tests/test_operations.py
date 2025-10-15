"""Unit tests for operations module"""

import pytest
from app.operations import Operation

class TestOperations:
    """Test all operation methods"""
    
    def test_add(self):
        """Test addition"""
        assert Operation.add(5, 3) == 8
        assert Operation.add(-5, 3) == -2
    
    def test_subtract(self):
        """Test subtraction"""
        assert Operation.subtract(5, 3) == 2
        assert Operation.subtract(3, 5) == -2
    
    def test_multiply(self):
        """Test multiplication"""
        assert Operation.multiply(5, 3) == 15
        assert Operation.multiply(-5, 3) == -15
    
    def test_divide(self):
        """Test division"""
        assert Operation.divide(6, 3) == 2
        assert Operation.divide(5, 2) == 2.5
    
    def test_divide_by_zero(self):
        """Test division by zero raises error"""
        with pytest.raises(ZeroDivisionError):
            Operation.divide(5, 0)
    
    def test_power(self):
        """Test power operation"""
        assert Operation.power(2, 3) == 8
        assert Operation.power(5, 0) == 1
    
    def test_root(self):
        """Test root operation"""
        assert Operation.root(9, 2) == 3
        assert Operation.root(27, 3) == 3
    
    def test_root_negative(self):
        """Test even root of negative number"""
        with pytest.raises(ValueError):
            Operation.root(-9, 2)
    
    def test_modulus(self):
        """Test modulus"""
        assert Operation.modulus(10, 3) == 1
        assert Operation.modulus(15, 4) == 3
    
    def test_modulus_by_zero(self):
        """Test modulus by zero raises error"""
        with pytest.raises(ZeroDivisionError):
            Operation.modulus(5, 0)
    
    def test_int_divide(self):
        """Test integer division"""
        assert Operation.int_divide(10, 3) == 3
        assert Operation.int_divide(15, 4) == 3
    
    def test_int_divide_by_zero(self):
        """Test integer division by zero"""
        with pytest.raises(ZeroDivisionError):
            Operation.int_divide(5, 0)
    
    def test_percent(self):
        """Test percentage calculation"""
        assert Operation.percent(50, 200) == 25
        assert Operation.percent(75, 300) == 25
    
    def test_percent_by_zero(self):
        """Test percentage with zero denominator"""
        with pytest.raises(ZeroDivisionError):
            Operation.percent(50, 0)
    
    def test_abs_diff(self):
        """Test absolute difference"""
        assert Operation.abs_diff(5, 3) == 2
        assert Operation.abs_diff(3, 5) == 2
        assert Operation.abs_diff(-5, -3) == 2