#!/usr/bin/env bash
# Create the virtualenv if needed, install dependencies, start the API.
#
#   ./run.sh              # port 8021
#   PORT=8025 ./run.sh    # custom port

set -e
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

PORT="${PORT:-8021}"
PYTHON="${PYTHON:-python3}"

if [ ! -d .venv ]; then
  echo "Creating .venv with $PYTHON…"
  "$PYTHON" -m venv .venv
  .venv/bin/python -m pip install --upgrade pip
  .venv/bin/python -m pip install -r requirements.txt
fi

echo "Starting Supertonic 3 API on http://0.0.0.0:$PORT"
echo "The model is downloaded on first run (~386 MB)."

export FINAL_API_PORT="$PORT"
exec .venv/bin/python final_api.py
