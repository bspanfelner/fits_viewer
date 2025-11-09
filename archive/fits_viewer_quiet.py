#!/usr/bin/env python3
"""
FITS Viewer Launcher - Suppresses Qt warnings
This wrapper launches the FITS viewer with Qt warnings suppressed
"""

import sys
import os
import subprocess

def main():
    # Set environment variables to suppress Qt warnings
    env = os.environ.copy()
    env.update({
        'QT_LOGGING_RULES': '*.debug=false;qt.*=false',
        'PYTHONWARNINGS': 'ignore::UserWarning',
        'QT_ASSUME_STDERR_HAS_CONSOLE': '1'
    })
    
    # Run the FITS viewer with stderr filtered
    script_dir = os.path.dirname(os.path.abspath(__file__))
    fits_viewer_path = os.path.join(script_dir, 'fits_viewer.py')
    
    # Build command
    cmd = [sys.executable, fits_viewer_path] + sys.argv[1:]
    
    # Run with filtered output
    process = subprocess.Popen(
        cmd,
        env=env,
        stdout=sys.stdout,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1
    )
    
    # Filter stderr in real-time
    qt_warnings = [
        'QSocketNotifier: Can only be used with threads started with QThread',
        'QObject::connect: Cannot queue arguments',
        'QPixmap: It is not safe to use pixmaps outside the GUI thread',
        'libpng warning:'
    ]
    
    while True:
        line = process.stderr.readline()
        if not line:
            break
        
        # Only show non-Qt warnings
        if not any(warning in line for warning in qt_warnings):
            sys.stderr.write(line)
            sys.stderr.flush()
    
    # Wait for process to complete
    process.wait()
    return process.returncode

if __name__ == '__main__':
    sys.exit(main())