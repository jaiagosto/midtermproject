"""Memento pattern for undo/redo functionality"""

class CalculatorMemento:
    """Stores calculator state for undo/redo"""
    
    def __init__(self, history):
        self._history = [calc for calc in history]
    
    def get_state(self):
        """Get saved state"""
        return [calc for calc in self._history]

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
        """Undo last operation - return the previous state"""
        if len(self.undo_stack) <= 1:
            return None
        
        current_state = self.undo_stack.pop()
        self.redo_stack.append(current_state)
        
        return self.undo_stack[-1].get_state()
    
    def redo(self):
        """Redo last undone operation"""
        if not self.redo_stack:
            return None
        
        state_to_restore = self.redo_stack.pop()
        self.undo_stack.append(state_to_restore)
        return state_to_restore.get_state()