"""Unit tests for history module"""

import pytest
import os
from app.history import CalculationHistory, LoggingObserver, AutoSaveObserver
from app.calculation import CalculationFactory
from app.logger import Logger

class TestCalculationHistory:
    """Test history management"""
    
    def test_add_calculation(self):
        """Test adding calculation to history"""
        history = CalculationHistory()
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        history.add_calculation(calc)
        assert len(history.get_history()) == 1
    
    def test_clear_history(self):
        """Test clearing history"""
        history = CalculationHistory()
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        history.add_calculation(calc)
        history.clear_history()
        assert len(history.get_history()) == 0
    
    def test_max_history_size(self):
        """Test history size limit"""
        history = CalculationHistory(max_size=2)
        for i in range(3):
            calc = CalculationFactory.create_calculation('add', i, 1)
            calc.execute()
            history.add_calculation(calc)
        assert len(history.get_history()) == 2
    
    def test_save_to_csv(self, tmp_path):
        """Test saving history to CSV"""
        history = CalculationHistory()
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        history.add_calculation(calc)
        
        filepath = tmp_path / "test_history.csv"
        history.save_to_csv(str(filepath))
        assert filepath.exists()
    
    def test_save_empty_history(self, tmp_path):
        """Test saving empty history"""
        history = CalculationHistory()
        filepath = tmp_path / "test_history.csv"
        history.save_to_csv(str(filepath))
        assert not filepath.exists()
    
    def test_load_from_csv(self, tmp_path):
        """Test loading history from CSV"""
        history = CalculationHistory()
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        history.add_calculation(calc)
        
        filepath = tmp_path / "test_history.csv"
        history.save_to_csv(str(filepath))
        
        df = history.load_from_csv(str(filepath))
        assert len(df) == 1
    
    def test_load_nonexistent_file(self):
        """Test loading from nonexistent file"""
        history = CalculationHistory()
        with pytest.raises(Exception):
            history.load_from_csv("nonexistent.csv")

class TestObservers:
    """Test observer pattern"""
    
    def test_logging_observer(self, tmp_path):
        """Test logging observer"""
        logger = Logger(str(tmp_path))
        observer = LoggingObserver(logger)
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        observer.update(calc)
    
    def test_autosave_observer(self, tmp_path):
        """Test autosave observer"""
        history = CalculationHistory()
        observer = AutoSaveObserver(history)
        calc = CalculationFactory.create_calculation('add', 5, 3)
        calc.execute()
        history.add_calculation(calc)
    
    def test_add_remove_observer(self):
        """Test adding and removing observers"""
        history = CalculationHistory()
        logger = Logger('logs')
        observer = LoggingObserver(logger)
        
        history.add_observer(observer)
        assert len(history.observers) == 1
        
        history.remove_observer(observer)
        assert len(history.observers) == 0