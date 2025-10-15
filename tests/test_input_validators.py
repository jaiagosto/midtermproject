"""Unit tests for input validators"""

import pytest
from app.input_validators import InputValidator
from app.exceptions import ValidationError

class TestInputValidator:
    """Test input validation"""
    
    def test_validate_valid_number(self):
        """Test validating valid number"""
        result = InputValidator.validate_number('5')
        assert result == 5.0
    
    def test_validate_negative_number(self):
        """Test validating negative number"""
        result = InputValidator.validate_number('-5')
        assert result == -5.0
    
    def test_validate_float_number(self):
        """Test validating float number"""
        result = InputValidator.validate_number('5.5')
        assert result == 5.5
    
    def test_validate_invalid_number(self):
        """Test validating invalid number"""
        with pytest.raises(ValidationError):
            InputValidator.validate_number('abc')
    
    def test_validate_number_exceeds_max(self):
        """Test number exceeding max value"""
        with pytest.raises(ValidationError):
            InputValidator.validate_number('2000000', max_value=1000000)
    
    def test_validate_valid_operation(self):
        """Test validating valid operation"""
        valid_ops = ['add', 'subtract', 'multiply']
        result = InputValidator.validate_operation('add', valid_ops)
        assert result == 'add'
    
    def test_validate_invalid_operation(self):
        """Test validating invalid operation"""
        valid_ops = ['add', 'subtract', 'multiply']
        with pytest.raises(ValidationError):
            InputValidator.validate_operation('invalid', valid_ops)