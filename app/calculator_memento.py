"""Memento pattern for undo/redo functionality"""

class CalculatorMemento:
    """Stores calculator state for undo/redo"""
    
    def __init__(self, history):
        self._history = history.copy()
    
    def get_state(self):
        """Get saved state"""
        return self._history

class CalculatorCaretaker:
    """Manages calculator states for undo/redo"""
    
    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []
    
    def save(self, history):
        """Save current state"""
        memento = CalculatorMemento(history)
        self.undo_stack.append(memento)
        self.redo_stack.clear()
    
    def undo(self):
        """Undo last operation"""
        if not self.undo_stack:
            return None
        
        memento = self.undo_stack.pop()
        self.redo_stack.append(memento)
        return memento.get_state()
    
    def redo(self):
        """Redo last undone operation"""
        if not self.redo_stack:
            return None
        
        memento = self.redo_stack.pop()
        self.undo_stack.append(memento)
        return memento.get_state()