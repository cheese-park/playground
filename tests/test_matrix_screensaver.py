import unittest
import sys
import io
from unittest.mock import patch, MagicMock
import os
import sys

# Add the parent directory to the path so we can import the matrix module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from matrix_screensaver.matrix import main


class TestMatrixScreensaver(unittest.TestCase):
    """Test cases for the matrix screensaver functionality."""

    @patch('sys.stdout', new_callable=io.StringIO)
    @patch('os.get_terminal_size')
    @patch('time.sleep')
    @patch('random.random')
    @patch('random.randint')
    @patch('random.choice')
    def test_red_color_in_output(self, mock_choice, mock_randint, mock_random, mock_sleep, mock_terminal_size, mock_stdout):
        """Test that the screensaver uses red color (ANSI code 31) for the tail characters."""
        # Setup mocks
        mock_terminal_size.return_value = os.terminal_size((10, 5))  # Small terminal for testing
        mock_random.side_effect = [0.03, 0.01, 0.01, 0.01, 0.01] * 10  # Trigger drop creation
        mock_randint.side_effect = [2, 4, 2, 4, 2, 4, 2, 4, 2, 4] * 10  # Drop positions and tail lengths
        mock_choice.return_value = 'A'  # Always return 'A' for consistency
        
        # Mock KeyboardInterrupt to stop the infinite loop after a few iterations
        def sleep_side_effect(duration):
            if mock_sleep.call_count >= 2:  # Stop after 2 iterations
                raise KeyboardInterrupt()
        
        mock_sleep.side_effect = sleep_side_effect
        
        # Run the main function
        main()
        
        # Get the output
        output = mock_stdout.getvalue()
        
        # Check that red color code (31) is present in the output
        self.assertIn('\033[31m', output, "Red color code (31) should be present in the output")
        
        # Check that green color code (32) is NOT present in the output
        self.assertNotIn('\033[32m', output, "Green color code (32) should not be present in the output")
        
        # Check that white color code (37) is still present for the head
        self.assertIn('\033[37m', output, "White color code (37) should be present for the head characters")

    def test_color_constants(self):
        """Test that we can verify the color codes used in the matrix module."""
        # Read the source file to verify the color codes
        matrix_file_path = os.path.join(os.path.dirname(__file__), '..', 'matrix_screensaver', 'matrix.py')
        
        with open(matrix_file_path, 'r') as f:
            content = f.read()
        
        # Verify red color code is present
        self.assertIn('\\033[31m', content, "Red color code should be in the source code")
        
        # Verify green color code is NOT present (except in comments)
        lines = content.split('\n')
        code_lines = [line for line in lines if not line.strip().startswith('#') and '\\033[32m' in line]
        self.assertEqual(len(code_lines), 0, "Green color code should not be in any non-comment lines")
        
        # Verify white color code is still present for head
        self.assertIn('\\033[37m', content, "White color code should be present for head characters")


if __name__ == '__main__':
    unittest.main()