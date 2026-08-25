#!/usr/bin/env bash

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"
VENV_DIR="$BACKEND_DIR/.venv"
echo "======================================"
echo "       Starting Gudely"
echo "======================================"

# Check backend environment
if [ ! -d "$VENV_DIR" ]; then
    echo "Backend environment not fond."
    echo "Run ./setup.sh first."
    exit 1
fi

# Check frontend dependencies
if [ ! -d "$FRONTEND_DIR/node_modules" ]; then
    echo "${FRONTEND_DIR}"
    echo "Frontend dependencies not found."
    echo "Run ./setup.sh first."
    exit 1
fi

# --------------------------------------
# Start backend
# --------------------------------------

echo ""
echo "Starting FastAPI backend..."

cd "$BACKEND_DIR"

source "$VENV_DIR/bin/activate"

uvicorn main:app --reload --host 127.0.0.1 --port 8000 > "$ROOT_DIR/backend.log" 2>&1 &

BACKEND_PID=$!

echo "Backend started."
echo "PID: $BACKEND_PID"
echo "URL: http://127.0.0.1:8000"

# --------------------------------------
# Start frontend
# --------------------------------------

echo ""
echo "Starting React frontend..."

cd "$FRONTEND_DIR"

npm run dev -- --host 127.0.0.1 > "$ROOT_DIR/frontend.log" 2>&1 &

FRONTEND_PID=$!

echo "Frontend started."
echo "PID: $FRONTEND_PID"
echo "URL: http://127.0.0.1:8080"

# --------------------------------------
# Cleanup
# --------------------------------------

cleanup() {
    echo ""
    echo "Stopping Guidely..."

    kill "$BACKEND_PID" 2>/dev/null || true
    kill "$FRONTEND_PID" 2>/dev/null || true

    echo "Guidely stopped."
}

trap cleanup INT TERM

echo ""
echo "======================================"
echo "       Guidely is running"
echo "======================================"
echo ""
echo "Frontend:"
echo "  http://127.0.0.1:8080"
echo ""
echo "Backend:"
echo "  http://127.0.0.1:8000"
echo ""
echo "Logs:"
echo "  backend.log"
echo "  frontend.log"
echo ""
echo "Press Ctrl+C to stop both."
echo ""

wait