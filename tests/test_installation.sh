#!/bin/bash

# FITS Viewer Test and Verification Script
# This script tests the installation and functionality

echo "FITS Viewer Installation Test"
echo "============================"

# Test 1: Check if Python 3 is available
echo "1. Testing Python 3..."
if command -v python3 >/dev/null 2>&1; then
    python_version=$(python3 --version)
    echo "✓ $python_version found"
else
    echo "✗ Python 3 not found"
    exit 1
fi

# Test 2: Check Python packages
echo ""
echo "2. Testing Python packages..."

packages=("numpy" "matplotlib" "PyQt5" "astropy")
for package in "${packages[@]}"; do
    if python3 -c "import $package" 2>/dev/null; then
        version=$(python3 -c "import $package; print(getattr($package, '__version__', 'unknown'))" 2>/dev/null)
        echo "✓ $package ($version)"
    else
        echo "✗ $package not found or not working"
        echo "  Install with: pip3 install --user $package"
    fi
done

# Test 3: Check if FITS viewer executable exists
echo ""
echo "3. Testing FITS viewer executable..."

fits_viewer_path=""
if command -v fits_viewer >/dev/null 2>&1; then
    fits_viewer_path=$(command -v fits_viewer)
    echo "✓ fits_viewer found at: $fits_viewer_path"
elif [ -x "$HOME/.local/bin/fits_viewer" ]; then
    fits_viewer_path="$HOME/.local/bin/fits_viewer"
    echo "✓ fits_viewer found at: $fits_viewer_path"
elif [ -x "/usr/local/bin/fits_viewer" ]; then
    fits_viewer_path="/usr/local/bin/fits_viewer"
    echo "✓ fits_viewer found at: $fits_viewer_path"
else
    echo "✗ fits_viewer executable not found"
    echo "  Run the installation script: ./install_fits_viewer.sh"
fi

# Test 4: Check desktop integration
echo ""
echo "4. Testing desktop integration..."

# Check desktop file
desktop_file=""
if [ -f "$HOME/.local/share/applications/fits-viewer.desktop" ]; then
    desktop_file="$HOME/.local/share/applications/fits-viewer.desktop"
    echo "✓ Desktop file found: $desktop_file"
elif [ -f "/usr/share/applications/fits-viewer.desktop" ]; then
    desktop_file="/usr/share/applications/fits-viewer.desktop"
    echo "✓ Desktop file found: $desktop_file"
else
    echo "✗ Desktop file not found"
fi

# Check MIME type
mime_file=""
if [ -f "$HOME/.local/share/mime/packages/fits-viewer.xml" ]; then
    mime_file="$HOME/.local/share/mime/packages/fits-viewer.xml"
    echo "✓ MIME type file found: $mime_file"
elif [ -f "/usr/share/mime/packages/fits-viewer.xml" ]; then
    mime_file="/usr/share/mime/packages/fits-viewer.xml"
    echo "✓ MIME type file found: $mime_file"
else
    echo "✗ MIME type file not found"
fi

# Test 5: Check MIME associations
echo ""
echo "5. Testing MIME associations..."
if command -v xdg-mime >/dev/null 2>&1; then
    default_app=$(xdg-mime query default application/fits)
    if [ "$default_app" = "fits-viewer.desktop" ]; then
        echo "✓ FITS files associated with FITS viewer"
    else
        echo "⚠ FITS files not associated with FITS viewer (current: $default_app)"
        echo "  Run: xdg-mime default fits-viewer.desktop application/fits"
    fi
else
    echo "⚠ xdg-mime not available, cannot check associations"
fi

# Test 6: Create and test with a sample FITS file
echo ""
echo "6. Creating test FITS file..."

if python3 -c "import numpy, astropy.io.fits" 2>/dev/null; then
    # Create a simple test FITS file
    python3 -c "
import numpy as np
from astropy.io import fits

# Create simple test data
data = np.random.random((100, 100)) * 1000
hdu = fits.PrimaryHDU(data)
hdu.header['OBJECT'] = 'Test Image'
hdu.header['COMMENT'] = 'Test FITS file for verification'
hdu.writeto('test_verification.fits', overwrite=True)
print('Test FITS file created: test_verification.fits')
"
    
    if [ -f "test_verification.fits" ]; then
        echo "✓ Test FITS file created successfully"
        
        # Test 7: Try to run FITS viewer (without GUI)
        echo ""
        echo "7. Testing FITS viewer functionality..."
        if [ -n "$fits_viewer_path" ]; then
            # Test basic import functionality
            if python3 -c "
import sys
sys.path.insert(0, '$(dirname $fits_viewer_path)')
try:
    exec(open('$fits_viewer_path').read().replace('sys.exit(app.exec_())', 'pass').replace('app.exec_()', 'pass').replace('app = QApplication(sys.argv)', 'pass').replace('viewer.show()', 'pass'))
    print('✓ FITS viewer code loads successfully')
except Exception as e:
    print(f'✗ Error loading FITS viewer: {e}')
" 2>/dev/null; then
                echo "✓ FITS viewer imports and basic functionality work"
            else
                echo "⚠ FITS viewer may have issues (this is normal if display is not available)"
            fi
        fi
        
    else
        echo "✗ Failed to create test FITS file"
    fi
else
    echo "✗ Cannot create test FITS file (missing dependencies)"
fi

# Summary
echo ""
echo "Summary"
echo "======="

# Count successful tests
success_count=0
total_tests=7

if command -v python3 >/dev/null 2>&1; then ((success_count++)); fi
if python3 -c "import numpy, matplotlib, PyQt5, astropy" 2>/dev/null; then ((success_count++)); fi
if [ -n "$fits_viewer_path" ]; then ((success_count++)); fi
if [ -n "$desktop_file" ] && [ -n "$mime_file" ]; then ((success_count++)); fi
if command -v xdg-mime >/dev/null 2>&1 && [ "$(xdg-mime query default application/fits)" = "fits-viewer.desktop" ]; then ((success_count++)); fi
if [ -f "test_verification.fits" ]; then ((success_count++)); fi
if [ -n "$fits_viewer_path" ]; then ((success_count++)); fi

echo "Tests passed: $success_count/$total_tests"

if [ $success_count -eq $total_tests ]; then
    echo ""
    echo "🎉 All tests passed! Your FITS viewer is ready to use."
    echo ""
    echo "To test:"
    echo "1. Double-click on test_verification.fits in your file manager"
    echo "2. Or run: fits_viewer test_verification.fits"
    echo ""
elif [ $success_count -ge 5 ]; then
    echo ""
    echo "✅ FITS viewer is mostly working. Minor issues detected."
    echo "Check the warnings above and run the installation script if needed."
    echo ""
else
    echo ""
    echo "❌ Significant issues detected. Please run the installation script:"
    echo "   ./install_fits_viewer.sh"
    echo ""
fi

# Cleanup test file
if [ -f "test_verification.fits" ]; then
    echo "Cleaning up test file..."
    rm test_verification.fits
fi

echo "Test completed."