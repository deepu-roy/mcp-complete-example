#!/bin/bash
# Quick setup script for the Calculator MCP Server using uv
# This script sets up the virtual environment and installs all dependencies

set -e

echo "================================"
echo "Calculator MCP Server Setup"
echo "================================"
echo

# Check if uv is installed
if command -v uv &> /dev/null; then
    echo "✅ Found uv: $(uv --version)"
    echo
    echo "Creating virtual environment and installing dependencies..."
    uv sync
else
    echo "⚠️  uv not found, using standard Python venv instead"
    echo "(For faster setup, install uv: https://docs.astral.sh/uv/)"
    echo
    echo "Creating virtual environment and installing dependencies..."
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
fi

echo
echo "================================"
echo "✅ Setup Complete!"
echo "================================"
echo
echo "Next steps:"
echo "1. Activate the virtual environment:"
echo "   source .venv/bin/activate"
echo
echo "2. Start the server with MCP Inspector (recommended):"
echo "   mcp dev calculator.py"
echo
echo "3. Or run the server without inspector:"
echo "   python calculator.py"
