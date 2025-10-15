"""Unit tests for config and memento"""

import pytest
import os
from app.calculator_config import CalculatorConfig
from app.calculator_memento import CalculatorMemento, CalculatorCaretaker
from app.calculation import CalculationFactory

class TestCalculatorConfig:
    """Test configuration management"""
    
    def test_config_defaults(self):
        """Test default configuration values"""
        config = CalculatorConfig()
        assert config.log_dir == 'logs'
        assert config.history_dir == 'history'
        assert config.max_history_size == 100
        assert config.auto_save == True
        assert config.precision == 2
    
    def test_config_creates_directories(self):
        """Test that config creates directories"""
        config = CalculatorConfig()
        assert os.path.exists(config.log_dir)
        assert os.path.exists(config.history_dir)

class TestMemento:
    """Test memento pattern"""
    
    def test_memento_stores_state(self):
        """Test memento stores calculation state"""
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc1.execute()
        history = [calc1]
        
        memento = CalculatorMemento(history)
        restored = memento.get_state()
        assert len(restored) == 1
    
    def test_memento_deep_copy(self):
        """Test memento creates copy of state"""
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc1.execute()
        history = [calc1]
        
        memento = CalculatorMemento(history)
        restored = memento.get_state()
        
        history.append(CalculationFactory.create_calculation('multiply', 2, 4))
        assert len(restored) == 1

class TestCaretaker:
    """Test caretaker for undo/redo"""
    
    def test_save_state(self):
        """Test saving state"""
        caretaker = CalculatorCaretaker()
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc1.execute()
        
        caretaker.save([calc1])
        assert len(caretaker.undo_stack) == 1
    
    def test_undo_with_one_state(self):
        """Test undo with only one state"""
        caretaker = CalculatorCaretaker()
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc1.execute()
        
        caretaker.save([calc1])
        result = caretaker.undo()
        assert result is None
    
    def test_undo_with_multiple_states(self):
        """Test undo with multiple states"""
        caretaker = CalculatorCaretaker()
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc2 = CalculationFactory.create_calculation('multiply', 2, 4)
        calc1.execute()
        calc2.execute()
        
        caretaker.save([calc1])
        caretaker.save([calc1, calc2])
        
        result = caretaker.undo()
        assert len(result) == 1
    
    def test_redo(self):
        """Test redo functionality"""
        caretaker = CalculatorCaretaker()
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc2 = CalculationFactory.create_calculation('multiply', 2, 4)
        calc1.execute()
        calc2.execute()
        
        caretaker.save([calc1])
        caretaker.save([calc1, calc2])
        
        caretaker.undo()
        result = caretaker.redo()
        assert len(result) == 2
    
    def test_redo_empty_stack(self):
        """Test redo with empty stack"""
        caretaker = CalculatorCaretaker()
        result = caretaker.redo()
        assert result is None
    
    def test_save_clears_redo_stack(self):
        """Test that save clears redo stack"""
        caretaker = CalculatorCaretaker()
        calc1 = CalculationFactory.create_calculation('add', 5, 3)
        calc1.execute()
        
        caretaker.save([calc1])
        caretaker.save([calc1])
        caretaker.undo()
        
        assert len(caretaker.redo_stack) > 0
        
        caretaker.save([calc1])
        assert len(caretaker.redo_stack) == 0