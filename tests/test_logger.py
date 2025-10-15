"""Unit tests for logger module"""

from app.logger import Logger

class TestLogger:
    """Test logging functionality"""
    
    def test_logger_info(self, tmp_path):
        """Test info logging"""
        logger = Logger(str(tmp_path))
        logger.info("Test info message")
    
    def test_logger_error(self, tmp_path):
        """Test error logging"""
        logger = Logger(str(tmp_path))
        logger.error("Test error message")
    
    def test_logger_warning(self, tmp_path):
        """Test warning logging"""
        logger = Logger(str(tmp_path))
        logger.warning("Test warning message")