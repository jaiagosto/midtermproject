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
    
    def test_show_history_empty(self, capsys):
        """Test showing empty history"""
        calc = Calculator()
        calc.show_history()
        captured = capsys.readouterr()
        assert "No calculations in history" in captured.out
    
    def test_show_history_with_calculations(self, capsys):
        """Test showing history with calculations"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.show_history()
        captured = capsys.readouterr()
        assert "Calculation History" in captured.out
        assert "Add" in captured.out
    
    def test_save_history(self, capsys):
        """Test manually saving history"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.save_history()
        captured = capsys.readouterr()
        assert "History saved" in captured.out
    
    def test_load_history_file_not_found(self, capsys):
        """Test loading history when file doesn't exist"""
        calc = Calculator()
        calc.load_history()
        captured = capsys.readouterr()
        assert "Error loading history" in captured.out
    
    def test_load_history_file_not_found(self, capsys, tmp_path):
        """Test loading history when file doesn't exist"""
        calc = Calculator()
        # Override history directory to use temporary path
        calc.config.history_dir = str(tmp_path / "nonexistent")
        calc.load_history()
        captured = capsys.readouterr()
        assert "Error loading history" in captured.out
    
    def test_show_help(self, capsys):
        """Test help menu display"""
        calc = Calculator()
        calc.show_help()
        captured = capsys.readouterr()
        assert "Calculator Commands" in captured.out
        assert "add" in captured.out
        assert "history" in captured.out
    
    def test_clear_history_output(self, capsys):
        """Test clear history output"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.clear_history()
        captured = capsys.readouterr()
        assert "History cleared" in captured.out
    
    def test_undo_nothing_to_undo(self, capsys):
        """Test undo with nothing to undo output"""
        calc = Calculator()
        calc.undo()
        captured = capsys.readouterr()
        assert "Nothing to undo" in captured.out
    
    def test_redo_nothing_to_redo(self, capsys):
        """Test redo with nothing to redo output"""
        calc = Calculator()
        calc.redo()
        captured = capsys.readouterr()
        assert "Nothing to redo" in captured.out
    
    def test_undo_success_output(self, capsys):
        """Test undo success message"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.calculate('multiply', 2, 4)
        calc.undo()
        captured = capsys.readouterr()
        assert "Undo successful" in captured.out
    
    def test_redo_success_output(self, capsys):
        """Test redo success message"""
        calc = Calculator()
        calc.calculate('add', 5, 3)
        calc.calculate('multiply', 2, 4)
        calc.undo()
        calc.redo()
        captured = capsys.readouterr()
        assert "Redo successful" in captured.out