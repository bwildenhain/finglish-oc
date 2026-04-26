#!/usr/bin/env bash

set -euo pipefail

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch
python -m pip install -U .[g2p]
git submodule update --init --recursive

cat <<'EOF'

Setup complete.

Activate the environment with:
  source .venv/bin/activate

Example:
  python -m fenglish --direction to-finglish "معاون"
EOF
