#!/bin/bash
# Activation script for the ProductItem API virtual environment

echo "🚀 Activating ProductItem API virtual environment..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Creating it now..."
    python3 -m venv venv
    echo "📦 Installing dependencies..."
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    echo "✅ Virtual environment created and dependencies installed!"
else
    echo "✅ Virtual environment found."
fi

# Activate virtual environment
source venv/bin/activate

echo "✅ Virtual environment activated!"
echo "🐍 Python version: $(python --version)"
echo "📦 Pip version: $(pip --version)"
echo ""
echo "To run the API:"
echo "  python run.py"
echo "  or"
echo "  python -m app.main"
echo ""
echo "To deactivate: deactivate"
