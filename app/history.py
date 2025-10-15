"""Calculation history management with Observer pattern"""

import pandas as pd
import os
from app.exceptions import HistoryError

class HistoryObserver:
    """Observer interface for history events"""
    
    def update(self, calculation):
        """Called when new calculation is added"""
        pass

class LoggingObserver(HistoryObserver):
    """Logs calculations"""
    
    def __init__(self, logger):
        self.logger = logger
    
    def update(self, calculation):
        self.logger.info(f"Calculation performed: {calculation}")

class AutoSaveObserver(HistoryObserver):
    """Auto-saves history to CSV"""
    
    def __init__(self, history_manager):
        self.history_manager = history_manager
    
    def update(self, calculation):
        self.history_manager.save_to_csv()

class CalculationHistory:
    """Manages calculation history with Observer pattern"""
    
    def __init__(self, max_size=100):
        self.history = []
        self.max_size = max_size
        self.observers = []
    
    def add_observer(self, observer):
        """Register observer"""
        self.observers.append(observer)
    
    def remove_observer(self, observer):
        """Unregister observer"""
        self.observers.remove(observer)
    
    def notify_observers(self, calculation):
        """Notify all observers of new calculation"""
        for observer in self.observers:
            observer.update(calculation)
    
    def add_calculation(self, calculation):
        """Add calculation to history"""
        self.history.append(calculation)
        if len(self.history) > self.max_size:
            self.history.pop(0)
        self.notify_observers(calculation)
    
    def get_history(self):
        """Get all history"""
        return self.history.copy()
    
    def clear_history(self):
        """Clear all history"""
        self.history.clear()
    
    def save_to_csv(self, filepath='history/calculations.csv'):
        """Save history to CSV using pandas"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        if not self.history:
            return
        
        data = {
            'operation': [calc.__class__.__name__.replace('Calculation', '') for calc in self.history],
            'operand_a': [calc.a for calc in self.history],
            'operand_b': [calc.b for calc in self.history],
            'result': [calc.result for calc in self.history],
            'timestamp': [calc.timestamp for calc in self.history]
        }
        
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False)
    
    def load_from_csv(self, filepath='history/calculations.csv'):
        """Load history from CSV using pandas"""
        if not os.path.exists(filepath):
            raise HistoryError(f"History file not found: {filepath}")
        
        df = pd.read_csv(filepath)
        return df