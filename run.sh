#!/bin/bash

# Terminate background jobs on exit
trap "kill 0" EXIT

# Colors for terminal styling
PURPLE='\033[0;35m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0;5m' # No Color
RESET='\033[0m'

clear
echo -e "${PURPLE}================================================================${RESET}"
echo -e "${BLUE}        _    _   _ _____ ___ ____ ____    _    __     _____ _______   ${RESET}"
echo -e "${CYAN}       / \  | \ | |_   _|_ _/ ___|  _ \  / \   \ \   / /_ _|_   _\ \  ${RESET}"
echo -e "${PURPLE}      / _ \ |  \| | | |  | | |  _| |_) |/ _ \   \ \ / / | |  | |  \ \ ${RESET}"
echo -e "${BLUE}     / ___ \| |\  | | |  | | |_| |  _ </ ___ \   \ V /  | |  | |   \ \ ${RESET}"
echo -e "${CYAN}    /_/   \_\_| \_| |_| |___\____|_| \_\_/   \_\   \_/  |___| |_|    \_\ ${RESET}"
echo -e "${PURPLE}================================================================${RESET}"
echo -e "${GREEN}    ANTIGRAVITY // Multi-Agent AI Career Intelligence Platform  ${RESET}"
echo -e "${PURPLE}================================================================${RESET}"

echo -e "\n${YELLOW}[1/3] Setting up Python Virtual Environment (venv)...${RESET}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}Virtual environment created!${RESET}"
else
    echo -e "${GREEN}Virtual environment already exists.${RESET}"
fi

echo -e "\n${YELLOW}[2/3] Activating environment and installing backend requirements...${RESET}"
source venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r backend/requirements.txt

echo -e "\n${YELLOW}[3/3] Installing frontend and script runner dependencies...${RESET}"
npm install
npm install --prefix frontend

echo -e "\n${GREEN}Setup complete! Launching development servers...${RESET}"
echo -e "${CYAN}Frontend running at:${RESET} http://localhost:5173"
echo -e "${CYAN}Backend running at:${RESET} http://localhost:8000"
echo -e "${PURPLE}Press Ctrl+C to terminate both servers.${RESET}"
echo -e "${PURPLE}================================================================${RESET}\n"

# Run concurrently via npm dev script
npm run dev
