#!/bin/bash

# FITS Viewer Installation Script for Virtual Environments
# This script installs the FITS viewer in the current virtual environment

set -e

echo "FITS Viewer Virtual Environment Installation"
echo "==========================================="

# Check if we're in a virtual environment
VENV_ACTIVE=$(python3 -c "import sys; print(hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix))")

if [ "$VENV_ACTIVE" != "True" ]; then
    echo "Warning: You don't appear to be in a virtual environment."
    echo "Consider activating your virtual environment first, or use the main install script."
    echo ""
    read -p "Continue anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check for Python 3
if ! command_exists python3; then
    echo "Error: Python 3 is required but not installed."
    echo "Please install Python 3 and try again."
    exit 1
fi

echo "✓ Python 3 found"

# Check for pip
if ! command_exists pip3 && ! python3 -m pip --version >/dev/null 2>&1; then
    echo "Error: pip is required but not installed."
    echo "Please install pip and try again."
    exit 1
fi

echo "✓ pip found"

# Install Python dependencies (without --user in venv)
echo "Installing Python dependencies in virtual environment..."

# List of required packages
PACKAGES=(
    "numpy"
    "matplotlib"
    "PyQt5"
    "astropy"
)

for package in "${PACKAGES[@]}"; do
    echo "Installing $package..."
    if command_exists pip3; then
        pip3 install "$package"
    else
        python3 -m pip install "$package"
    fi
done

echo "✓ Python dependencies installed"

# Determine installation directories
if [[ $EUID -eq 0 ]]; then
    # System-wide installation
    INSTALL_DIR="/usr/local/bin"
    DESKTOP_DIR="/usr/share/applications"
    MIME_DIR="/usr/share/mime/packages"
    ICON_DIR="/usr/share/pixmaps"
    echo "Installing system-wide..."
else
    # User installation
    INSTALL_DIR="$HOME/.local/bin"
    DESKTOP_DIR="$HOME/.local/share/applications"
    MIME_DIR="$HOME/.local/share/mime/packages"
    ICON_DIR="$HOME/.local/share/pixmaps"
    echo "Installing for current user..."
    
    # Create directories if they don't exist
    mkdir -p "$INSTALL_DIR"
    mkdir -p "$DESKTOP_DIR"
    mkdir -p "$MIME_DIR"
    mkdir -p "$ICON_DIR"
fi

# Copy the main script
echo "Installing FITS viewer executable..."
cp fits_viewer.py "$INSTALL_DIR/fits_viewer"
chmod +x "$INSTALL_DIR/fits_viewer"

# Update the shebang to use the current Python environment
if [ "$VENV_ACTIVE" = "True" ]; then
    PYTHON_PATH=$(which python3)
    sed -i "1s|.*|#!$PYTHON_PATH|" "$INSTALL_DIR/fits_viewer"
    echo "✓ Updated executable to use virtual environment Python: $PYTHON_PATH"
fi

echo "✓ FITS viewer installed to $INSTALL_DIR/fits_viewer"

# Install desktop file
echo "Installing desktop integration..."
cp fits-viewer.desktop "$DESKTOP_DIR/"

# Update the desktop file to use the correct path
sed -i "s|Exec=.*|Exec=$INSTALL_DIR/fits_viewer %F|" "$DESKTOP_DIR/fits-viewer.desktop"

echo "✓ Desktop file installed and configured"

# Install MIME type
cp fits-viewer.xml "$MIME_DIR/"
echo "✓ MIME type definition installed"

# Create a simple icon (if not exists)
ICON_PATH="$ICON_DIR/fits-viewer.png"
if [ ! -f "$ICON_PATH" ]; then
    echo "Creating icon..."
    # Create a simple icon using ImageMagick if available
    if command_exists convert; then
        convert -size 48x48 xc:none -fill '#3498db' -draw 'circle 24,24 24,4' \
                -fill white -pointsize 16 -gravity center -annotate +0+0 'FITS' \
                "$ICON_PATH" 2>/dev/null || true
    fi
    
    # If ImageMagick failed or isn't available, copy a generic icon or create placeholder
    if [ ! -f "$ICON_PATH" ]; then
        # Try to find a suitable existing icon
        for icon_path in /usr/share/pixmaps/{image-x-generic,applications-science,text-x-generic}.png; do
            if [ -f "$icon_path" ]; then
                cp "$icon_path" "$ICON_PATH"
                break
            fi
        done
    fi
fi

# Update MIME database
echo "Updating MIME database..."
if [[ $EUID -eq 0 ]]; then
    update-mime-database /usr/share/mime
else
    update-mime-database "$HOME/.local/share/mime"
fi
echo "✓ MIME database updated"

# Update desktop database
echo "Updating desktop database..."
if [[ $EUID -eq 0 ]]; then
    update-desktop-database /usr/share/applications
else
    update-desktop-database "$HOME/.local/share/applications"
fi
echo "✓ Desktop database updated"

# Set as default application for FITS files
echo "Setting FITS viewer as default for FITS files..."
if command_exists xdg-mime; then
    xdg-mime default fits-viewer.desktop application/fits
    xdg-mime default fits-viewer.desktop image/fits
    echo "✓ Default application set"
else
    echo "⚠ xdg-mime not found, you may need to set the default application manually"
fi

# Add to PATH if not already there (for user installation)
if [[ $EUID -ne 0 ]]; then
    SHELL_RC=""
    if [ -f "$HOME/.bashrc" ]; then
        SHELL_RC="$HOME/.bashrc"
    elif [ -f "$HOME/.bash_profile" ]; then
        SHELL_RC="$HOME/.bash_profile"
    elif [ -f "$HOME/.zshrc" ]; then
        SHELL_RC="$HOME/.zshrc"
    fi
    
    if [ -n "$SHELL_RC" ]; then
        if ! grep -q "$HOME/.local/bin" "$SHELL_RC"; then
            echo "" >> "$SHELL_RC"
            echo "# Added by FITS Viewer installer" >> "$SHELL_RC"
            echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$SHELL_RC"
            echo "✓ Added $HOME/.local/bin to PATH in $SHELL_RC"
            echo "  Please restart your terminal or run: source $SHELL_RC"
        fi
    fi
fi

echo ""
echo "🎉 Virtual Environment Installation completed successfully!"
echo ""

# Show environment info
if [ "$VENV_ACTIVE" = "True" ]; then
    echo "Virtual Environment Details:"
    echo "  Python executable: $(which python3)"
    echo "  Virtual env: $VIRTUAL_ENV"
    echo "  FITS viewer will use this Python environment"
    echo ""
fi

echo "Usage:"
echo "  - Double-click any .fits, .fit, or .fts file to open with FITS Viewer"
echo "  - Run from command line: fits_viewer [filename]"
echo "  - Run without arguments to open file dialog: fits_viewer"
echo ""

# Test the installation
echo "Testing installation..."
if command -v fits_viewer >/dev/null 2>&1 || [ -x "$INSTALL_DIR/fits_viewer" ]; then
    echo "✓ FITS viewer executable is accessible"
    
    # Test basic functionality
    echo "Testing basic functionality..."
    if python3 -c "import numpy, matplotlib, PyQt5, astropy; print('✓ All required packages available')" 2>/dev/null; then
        echo "✓ All dependencies working"
    else
        echo "⚠ Some dependencies may have issues"
    fi
else
    echo "⚠ Warning: fits_viewer may not be in your PATH"
    echo "  You can run it directly: $INSTALL_DIR/fits_viewer"
fi

echo ""
echo "Installation completed! The FITS viewer is configured to use your current virtual environment."