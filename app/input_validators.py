"""Input validation for calculator operations"""

from app.exceptions import ValidationError

class InputValidator:
    """Validates calculator inputs"""
    
    @staticmethod
    def validate_number(value, max_value=1000000):
        """Validate numeric input"""
        try:
            num = float(value)
            if abs(num) > max_value:
                raise ValidationError(f"Value exceeds maximum allowed: {max_value}")
            return num
        except ValueError:
            raise ValidationError(f"Invalid number: {value}")
    
    @staticmethod
    def validate_operation(operation, valid_ops):
        """Validate operation name"""
        if operation not in valid_ops:
            raise ValidationError(f"Unknown operation: {operation}")
        return operation