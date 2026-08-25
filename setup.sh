#!/usr/bin/env bash

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"
VENV_DIR="$BACKEND_DIR/.venv"

echo "======================================"
echo "       Guidely Setup"
echo "======================================"

# --------------------------------------
# Check required system tools
# --------------------------------------

echo ""
echo "[1/7] Checking system requirements..."

if ! command -v python3 >/dev/null 2>&1; then
    echo "ERROR: python3 is not installed."
    exit 1
fi

if ! command -v node >/dev/null 2>&1; then
    echo "ERROR: Node.js is not installed."
    exit 1
fi

if ! command -v npm >/dev/null 2>&1; then
    echo "ERROR: npm is not installed."
    exit 1
fi

echo "Python: $(python3 --version)"
echo "Node:   $(node --version)"
echo "npm:    $(npm --version)"

# --------------------------------------
# Create Python virtual environment
# --------------------------------------

echo ""
echo "[2/7] Creating Python virtual environment..."

if [ ! -d "$VENV_DIR" ]; then
    python3 -m venv "$VENV_DIR"
    echo "Created $VENV_DIR"
else
    echo "Virtual environment already exists."
fi

source "$VENV_DIR/bin/activate"

python -m pip install --upgrade pip

# --------------------------------------
# Install normal backend dependencies
# --------------------------------------

echo ""
echo "[3/7] Installing backend dependencies..."

pip install \
    "fastapi==0.141.1" \
    "uvicorn==0.52.4" \
    "pydantic==2.13.4" \
    "python-multipart" \
    "python-dotenv" \
    "openai" \
    "numpy"

# --------------------------------------
# Install CPU-only PyTorch
# --------------------------------------

echo ""
echo "[4/7] Installing CPU-only PyTorch..."

pip install \
    torch \
    --index-url https://download.pytorch.org/whl/cpu

# --------------------------------------
# Install embedding/vector dependencies
# --------------------------------------

echo ""
echo "[5/7] Installing embedding and vector dependencies..."

pip install \
    "sentence-transformers==5.6.1" \
    "faiss-cpu"

# --------------------------------------
# Frontend dependencies
# --------------------------------------

echo ""
echo "[6/7] Installing frontend dependencies..."

if [ ! -d "$FRONTEND_DIR" ]; then
    echo "ERROR: Frontend directory not found:"
    echo "$FRONTEND_DIR"
    exit 1
fi

cd "$FRONTEND_DIR"

npm install

# --------------------------------------
# Environment setup
# --------------------------------------

echo ""
echo "[7/7] Preparing environment..."

cd "$ROOT_DIR"

if [ ! -f "$BACKEND_DIR/.env" ]; then

    if [ -f "$ROOT_DIR/.env.example" ]; then
        cp "$ROOT_DIR/.env.example" "$BACKEND_DIR/.env"
        echo "Created backend/.env from .env.example"
        echo ""
        echo "IMPORTANT:"
        echo "Set your OPENROUTER_API_KEY in:"
        echo "$BACKEND_DIR/.env"
    else
        cat > "$BACKEND_DIR/.env" <<'EOF'
OPENROUTER_API_KEY=
EOF

        echo "Created backend/.env"
        echo ""
        echo "IMPORTANT:"
        echo "Set your OPENROUTER_API_KEY in:"
        echo "$BACKEND_DIR/.env"
    fi

else
    echo "backend/.env already exists. Keeping it."
fi

# --------------------------------------
# Create required data directories
# --------------------------------------

mkdir -p "$BACKEND_DIR/data/sample-docs"

# --------------------------------------
# Verify installation
# --------------------------------------

echo ""
echo "======================================"
echo "       Verifying installation"
echo "======================================"

cd "$BACKEND_DIR"

python - <<'PY'
import fastapi
import uvicorn
import numpy
import faiss
import torch
import sentence_transformers
import openai

print("FastAPI:             OK")
print("Uvicorn:             OK")
print("NumPy:               OK")
print("FAISS:               OK")
print("PyTorch:             OK")
print("Sentence Transformers: OK")
print("OpenAI client:       OK")

print()
print("PyTorch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("WARNING: CUDA is available.")
else:
    print("Using CPU inference.")
PY

echo ""
echo "======================================"
echo "       Setup complete!"
echo "======================================"
echo ""
echo "Next steps:"
echo ""
echo "1. Add your OpenRouter API key:"
echo "   nano backend/.env"
echo ""
echo "2. Start Guidely:"
echo "   ./start.sh"
echo ""