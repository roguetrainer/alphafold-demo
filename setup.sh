#!/bin/bash

# AlphaFold Examples - Setup Script
# This script sets up the Python environment and installs all dependencies

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_info() {
    echo -e "${BLUE}[ℹ]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[⚠]${NC} $1"
}

echo "╔════════════════════════════════════════════════════════════╗"
echo "║        AlphaFold Examples - Setup Script                  ║"
echo "║        Setting up Python environment and dependencies     ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check Python version
print_info "Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
    
    if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 8 ]; then
        print_status "Python $PYTHON_VERSION detected (✓ >= 3.8)"
        PYTHON_CMD=python3
    else
        print_error "Python 3.8+ required, found $PYTHON_VERSION"
        exit 1
    fi
else
    print_error "Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is available
print_info "Checking for pip..."
if command -v pip3 &> /dev/null; then
    print_status "pip3 found"
    PIP_CMD=pip3
elif command -v pip &> /dev/null; then
    print_status "pip found"
    PIP_CMD=pip
else
    print_error "pip not found. Please install pip."
    exit 1
fi

# Create virtual environment
print_info "Creating virtual environment..."
if [ -d "venv" ]; then
    print_warning "Virtual environment already exists. Removing old environment..."
    rm -rf venv
fi

$PYTHON_CMD -m venv venv
print_status "Virtual environment created"

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
print_info "Upgrading pip..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
print_status "pip upgraded"

# Install dependencies
print_info "Installing dependencies from requirements.txt..."
echo ""
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    print_status "All dependencies installed successfully"
else
    print_error "Failed to install dependencies"
    exit 1
fi

echo ""
print_info "Verifying installation..."

# Test imports
$PYTHON_CMD -c "
import sys
import numpy
import matplotlib
import scipy
from Bio import SeqUtils

print('NumPy version:', numpy.__version__)
print('Matplotlib version:', matplotlib.__version__)
print('SciPy version:', scipy.__version__)
print('Biopython installed: ✓')
" 2>&1

if [ $? -eq 0 ]; then
    echo ""
    print_status "Installation verified successfully!"
else
    print_error "Installation verification failed"
    exit 1
fi

# Check if Jupyter is installed
echo ""
if $PYTHON_CMD -c "import jupyter" 2>/dev/null; then
    print_status "Jupyter notebook installed"
    JUPYTER_INSTALLED=true
else
    print_warning "Jupyter notebook not installed (optional)"
    JUPYTER_INSTALLED=false
fi

# Run a quick test
echo ""
print_info "Running quick test..."
$PYTHON_CMD alphafold_hello_world_complete.py > /dev/null 2>&1

if [ $? -eq 0 ]; then
    print_status "Test completed successfully!"
    print_info "Output saved to: alphafold_hello_world.png"
else
    print_warning "Test script encountered issues (this may be normal)"
fi

# Print summary
echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                    Setup Complete!                         ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
print_status "Environment: ./venv"
print_status "Python: $PYTHON_VERSION"
print_status "Dependencies: Installed"
echo ""
echo "Next steps:"
echo ""
echo "  1. Activate the virtual environment:"
echo "     ${GREEN}source venv/bin/activate${NC}"
echo ""
echo "  2. Run the demo script:"
echo "     ${GREEN}python alphafold_hello_world_complete.py${NC}"
echo ""

if [ "$JUPYTER_INSTALLED" = true ]; then
    echo "  3. Or launch the Jupyter notebook:"
    echo "     ${GREEN}jupyter notebook alphafold_examples.ipynb${NC}"
    echo ""
fi

echo "  Additional commands:"
echo "     ${BLUE}python -c 'from Bio.SeqUtils.ProtParam import ProteinAnalysis; print(\"Ready!\")${NC}'  # Test import"
echo "     ${BLUE}deactivate${NC}                                      # Exit virtual environment"
echo ""
echo "Documentation:"
echo "  - README.md              # Full documentation"
echo "  - ALPHAFOLD_GUIDE.md     # Comprehensive guide"
echo "  - alphafold_examples.ipynb  # Interactive tutorial"
echo ""
echo "For issues, see: https://github.com/yourusername/alphafold-examples/issues"
echo ""
print_status "Happy protein structure prediction! 🧬"
echo ""
