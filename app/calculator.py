"""Main calculator class with REPL interface"""

from app.calculation import CalculationFactory
from app.history import CalculationHistory, LoggingObserver, AutoSaveObserver
from app.calculator_memento import CalculatorCaretaker
from app.calculator_config import CalculatorConfig
from app.logger import Logger
from app.input_validators import InputValidator
from app.exceptions import ValidationError, OperationError

class Calculator:
    """Main calculator with REPL interface"""
    
    def __init__(self):
        self.config = CalculatorConfig()
        self.logger = Logger(self.config.log_dir)
        self.history_manager = CalculationHistory(self.config.max_history_size)
        self.caretaker = CalculatorCaretaker()
        
        # Setup observers
        logging_observer = LoggingObserver(self.logger)
        self.history_manager.add_observer(logging_observer)
        
        if self.config.auto_save:
            autosave_observer = AutoSaveObserver(self.history_manager)
            self.history_manager.add_observer(autosave_observer)
        
        self.logger.info("Calculator initialized")
    
    def calculate(self, operation, a, b):
        """Perform calculation"""
        try:
            # Validate inputs
            a = InputValidator.validate_number(a, self.config.max_input_value)
            b = InputValidator.validate_number(b, self.config.max_input_value)
            
            # Create and execute calculation
            calc = CalculationFactory.create_calculation(operation, a, b)
            result = calc.execute()
            
            # Round result based on precision
            result = round(result, self.config.precision)
            calc.result = result
            
            # Add to history
            self.history_manager.add_calculation(calc)
            
            # Save state AFTER calculation for undo
            self.caretaker.save(self.history_manager.get_history())
            
            return result
            
        except (ValidationError, OperationError, ZeroDivisionError, ValueError) as e:
            self.logger.error(f"Calculation error: {str(e)}")
            raise
    
    def show_history(self):
        """Display calculation history"""
        history = self.history_manager.get_history()
        if not history:
            print("No calculations in history")
            return
        
        print("\n=== Calculation History ===")
        for i, calc in enumerate(history, 1):
            print(f"{i}. {calc}")
        print()
    
    def clear_history(self):
        """Clear calculation history"""
        self.history_manager.clear_history()
        print("History cleared")
    
    def undo(self):
        """Undo last calculation"""
        previous_state = self.caretaker.undo()
        if previous_state is None:
            print("Nothing to undo")
            return
        
        self.history_manager.history = previous_state.copy()
        print("Undo successful")
    
    def redo(self):
        """Redo last undone calculation"""
        next_state = self.caretaker.redo()
        if next_state is None:
            print("Nothing to redo")
            return
        
        self.history_manager.history = next_state.copy()
        print("Redo successful")
    
    def save_history(self):
        """Manually save history"""
        filepath = f"{self.config.history_dir}/calculations.csv"
        self.history_manager.save_to_csv(filepath)
        print(f"History saved to {filepath}")
    
    def load_history(self):
        """Load history from file"""
        filepath = f"{self.config.history_dir}/calculations.csv"
        try:
            df = self.history_manager.load_from_csv(filepath)
            print(f"Loaded {len(df)} calculations from {filepath}")
            print(df)
        except Exception as e:
            print(f"Error loading history: {str(e)}")
    
    def show_help(self):
        """Display help menu"""
        print("\n=== Calculator Commands ===")
        print("Operations:")
        for op in CalculationFactory.get_operations():
            print(f"  {op} <num1> <num2>")
        print("\nCommands:")
        print("  history - Show calculation history")
        print("  clear - Clear history")
        print("  undo - Undo last calculation")
        print("  redo - Redo last undone calculation")
        print("  save - Save history to file")
        print("  load - Load history from file")
        print("  help - Show this help menu")
        print("  exit - Exit calculator")
        print()
    
    def repl(self): # pragma: no cover
        """Run REPL interface"""
        print("Calculator started. Type 'help' for commands.")
        
        while True:
            try:
                user_input = input("\nCalculator> ").strip().lower()
                
                if not user_input:
                    continue
                
                parts = user_input.split()
                command = parts[0]
                
                if command == 'exit':
                    print("Goodbye!")
                    break
                
                elif command == 'help':
                    self.show_help()
                
                elif command == 'history':
                    self.show_history()
                
                elif command == 'clear':
                    self.clear_history()
                
                elif command == 'undo':
                    self.undo()
                
                elif command == 'redo':
                    self.redo()
                
                elif command == 'save':
                    self.save_history()
                
                elif command == 'load':
                    self.load_history()
                
                elif command in CalculationFactory.get_operations():
                    if len(parts) != 3:
                        print("Usage: <operation> <num1> <num2>")
                        continue
                    
                    result = self.calculate(command, parts[1], parts[2])
                    print(f"Result: {result}")
                
                else:
                    print(f"Unknown command: {command}. Type 'help' for commands.")
            
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            
            except Exception as e:
                print(f"Error: {str(e)}")