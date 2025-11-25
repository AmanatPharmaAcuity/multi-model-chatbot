#!/bin/bash

echo "========================================"
echo "Starting Public Access Setup"
echo "========================================"
echo ""

# Check if ngrok is installed
if ! command -v ngrok &> /dev/null; then
    echo "[ERROR] ngrok is not installed"
    echo ""
    echo "Please:"
    echo "1. Download ngrok from https://ngrok.com/download"
    echo "2. Add to PATH or place in this directory"
    echo "3. Sign up at https://dashboard.ngrok.com/signup"
    echo "4. Get your authtoken and run: ngrok config add-authtoken YOUR_TOKEN"
    echo ""
    exit 1
fi

echo "[INFO] Starting ngrok tunnel on port 8000..."
echo "[INFO] Your backend will be accessible via the ngrok URL shown below"
echo "[INFO] Press Ctrl+C to stop"
echo ""
echo "========================================"
echo ""

# Start ngrok
ngrok http 8000

