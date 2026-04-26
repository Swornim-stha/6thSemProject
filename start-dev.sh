#!/bin/bash

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Book Recommender - Development Setup${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# Function to cleanup processes on exit
cleanup() {
    echo -e "\n${YELLOW}Shutting down all services...${NC}"
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    wait $BACKEND_PID $FRONTEND_PID 2>/dev/null
    echo -e "${GREEN}All services stopped.${NC}"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup EXIT INT TERM

# ===== START BACKEND =====
echo -e "${GREEN}Starting Backend...${NC}"
cd "$SCRIPT_DIR/backend"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Virtual environment not found. Creating venv...${NC}"
    python3 -m venv venv
fi

# Activate venv and start the backend
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo -e "${GREEN}✓ Backend starting on http://127.0.0.1:5000${NC}"
python app.py &
BACKEND_PID=$!
echo ""

# Give backend a moment to start
sleep 2

# ===== START FRONTEND =====
echo -e "${GREEN}Starting Frontend...${NC}"
cd "$SCRIPT_DIR/frontend"

echo -e "${GREEN}✓ Frontend starting on http://localhost:5173${NC}"
npm run dev &
FRONTEND_PID=$!
echo ""

echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}✓ All services are running!${NC}"
echo -e "${BLUE}========================================${NC}"
echo -e "${YELLOW}Backend:  http://127.0.0.1:5000${NC}"
echo -e "${YELLOW}Frontend: http://localhost:5173${NC}"
echo -e "${BLUE}${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop all services${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
