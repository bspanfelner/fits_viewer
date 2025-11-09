#!/usr/bin/env python3
"""
Qt Warning Suppressor Context Manager
Simple solution to suppress Qt warnings without affecting functionality
"""

import sys
import os
import contextlib
from io import StringIO

@contextlib.contextmanager
def suppress_qt_warnings():
    """Context manager to suppress Qt warnings temporarily"""
    # Store original stderr
    original_stderr = sys.stderr
    
    # Create a custom stderr that filters Qt warnings
    class FilteredStderr:
        def __init__(self, original):
            self.original = original
            self.buffer = StringIO()
            
        def write(self, data):
            # Filter out specific Qt warnings
            qt_warnings = [
                'QSocketNotifier: Can only be used with threads started with QThread',
                'QObject::connect: Cannot queue arguments',
                'QPixmap: It is not safe to use pixmaps outside the GUI thread',
                'QObject::moveToThread:',
                'Qt: Session management error:'
            ]
            
            if not any(warning in data for warning in qt_warnings):
                self.original.write(data)
                
        def flush(self):
            self.original.flush()
    
    try:
        # Replace stderr with filtered version
        sys.stderr = FilteredStderr(original_stderr)
        yield
    finally:
        # Restore original stderr
        sys.stderr = original_stderr

def setup_qt_environment():
    """Set up Qt environment to minimize warnings"""
    # Set Qt environment variables
    qt_vars = {
        'QT_LOGGING_RULES': '*.debug=false;qt.qpa.*=false;qt.pointer.*=false',
        'QT_ASSUME_STDERR_HAS_CONSOLE': '1',
        'QT_AUTO_SCREEN_SCALE_FACTOR': '1',
        'QT_ENABLE_HIGHDPI_SCALING': '1'
    }
    
    for var, value in qt_vars.items():
        os.environ.setdefault(var, value)

if __name__ == "__main__":
    # Test the suppressor
    setup_qt_environment()
    
    with suppress_qt_warnings():
        print("This will show")
        
        # Simulate Qt warning
        sys.stderr.write("QSocketNotifier: Can only be used with threads started with QThread\n")
        
        print("This will also show")
    
    print("Qt warning suppressor test completed")