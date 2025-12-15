#!/bin/bash

echo "========================================"
echo "Cloud-Based Image Access Control System"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created!"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
echo "Checking dependencies..."
if ! pip show Flask > /dev/null 2>&1; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo "Dependencies installed!"
    echo ""
else
    echo "Dependencies already installed."
    echo ""
fi

# Check if database exists
if [ ! -f "image_access.db" ]; then
    echo "Initializing database..."
    python init_db.py
    echo "Database initialized!"
    echo ""
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "WARNING: .env file not found!"
    echo "Please create a .env file with your configuration."
    echo "See SETUP.md for details."
    echo ""
    read -p "Press enter to continue anyway..."
fi

# Run the application
echo "Starting application..."
echo ""
echo "Application will be available at: http://localhost:5000"
echo ""
echo "Default Admin Credentials:"
echo "  Email: admin@example.com"
echo "  Password: admin123"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
python app.py

