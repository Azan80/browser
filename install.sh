#!/bin/bash

# Installation script for Minimal Browser

echo "======================================="
echo "  Minimal Browser - Installation"
echo "======================================="
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.7 or higher from https://www.python.org/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Python version: $PYTHON_VERSION"
echo ""

# Install dependencies
echo "Installing dependencies..."
echo ""

pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "======================================="
    echo "  ✓ Installation Complete!"
    echo "======================================="
    echo ""
    echo "To run the browser, use:"
    echo "  python3 main.py"
    echo ""
else
    echo ""
    echo "❌ Installation failed!"
    echo "Please check the error messages above."
    exit 1
fi
