"""Unit tests for main calculator"""

import pytest
import os
from app.calculator import Calculator
from app.exceptions import ValidationError

class TestCalculator:
    """Test calculator functionality"""
    
    def test_calculator_init(self):
        """Test calculator initialization"""
        calc = Calculator()
        assert calc.config is not None
        assert calc.logger is not None
        assert calc.history_manager is not None
    
    def test_calculate_add(self):
        """Test calculation"""
        calc = Calculator()
        result = calc.calculate('add', 5, 3)
        assert result == 8
    
    def test_calculate_invalid_input(self):
        """Test calculation with invalid input"""
        calc = Calculator()
        with pytest.raises(ValidationError):
            calc.calculate('add', 'abc', 3)
    
    def test_calculate_divide_by_zero(self):
        """Test division by zero"""
        calc = Calculator()
        with pytest.raises(ZeroDivisionError):
            calc.calculate('divide', 5, 0)
    
    def test_history_management(self):
        """Test history is tracked"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        history = calc.history_manager.get_history()
        assert len(history) == 1
    
    def test_multiple_calculations(self):
        """Test multiple calculations"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.calculate('multiply', 2, 4)
        history = calc.history_manager.get_history()
        assert len(history) == 2
    
    def test_undo_redo(self):
        """Test undo/redo functionality"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.calculate('multiply', 2, 4)
        
        calc.undo()
        assert len(calc.history_manager.get_history()) == 1
        
        calc.redo()
        assert len(calc.history_manager.get_history()) == 2
    
    def test_clear_history(self):
        """Test clearing history"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.clear_history()
        assert len(calc.history_manager.get_history()) == 0
    
    def test_undo_with_empty_history(self):
        """Test undo with no history"""
        calc = Calculator()
        calc.undo()  # Should not crash
        assert len(calc.history_manager.get_history()) == 0
    
    def test_redo_with_empty_stack(self):
        """Test redo with nothing to redo"""
        calc = Calculator()
        calc.redo()  # Should not crash
        assert len(calc.history_manager.get_history()) == 0
    
    def test_precision_rounding(self):
        """Test result precision"""
        calc = Calculator()
        result = calc.calculate('divide', 10, 3)
        assert result == 3.33  # Should be rounded to 2 decimal places
    
    def test_max_input_validation(self):
        """Test max input value validation"""
        calc = Calculator()
        with pytest.raises(ValidationError):
            calc.calculate('add', 2000000, 3)