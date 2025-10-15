"""Configuration management using environment variables"""

import os
from dotenv import load_dotenv

class CalculatorConfig:
    """Manages calculator configuration from .env file"""
    
    def __init__(self):
        load_dotenv()
        
        self.log_dir = os.getenv('CALCULATOR_LOG_DIR', 'logs')
        self.history_dir = os.getenv('CALCULATOR_HISTORY_DIR', 'history')
        self.max_history_size = int(os.getenv('CALCULATOR_MAX_HISTORY_SIZE', '100'))
        self.auto_save = os.getenv('CALCULATOR_AUTO_SAVE', 'true').lower() == 'true'
        self.precision = int(os.getenv('CALCULATOR_PRECISION', '2'))
        self.max_input_value = float(os.getenv('CALCULATOR_MAX_INPUT_VALUE', '1000000'))
        self.default_encoding = os.getenv('CALCULATOR_DEFAULT_ENCODING', 'utf-8')
        
        os.makedirs(self.log_dir, exist_ok=True)
        os.makedirs(self.history_dir, exist_ok=True)