#!/usr/bin/env bash

set -euo pipefail

mode="auto"

for arg in "$@"; do
  case "$arg" in
    --help|-h)
      printf 'Usage: %s [--gpu|--cpu]\n' "$0"
      printf '  --gpu  Force GPU-capable torch install.\n'
      printf '  --cpu  Force CPU-only torch install.\n'
      exit 0
      ;;
    --gpu)
      mode="gpu"
      ;;
    --cpu)
      mode="cpu"
      ;;
    *)
      printf 'Unknown option: %s\n' "$arg" >&2
      printf 'Usage: %s [--gpu|--cpu]\n' "$0" >&2
      exit 2
      ;;
  esac
done

has_nvidia_gpu() {
  command -v nvidia-smi >/dev/null 2>&1 && nvidia-smi -L >/dev/null 2>&1
}

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip

torch_install_cmd=(python -m pip install --index-url https://download.pytorch.org/whl/cpu torch)
gpu_enabled=false

if [[ "$mode" == "gpu" ]] || [[ "$mode" == "auto" && has_nvidia_gpu ]]; then
  torch_install_cmd=(python -m pip install torch)
  gpu_enabled=true
fi

"${torch_install_cmd[@]}"
python -m pip install -U .[g2p]
git submodule update --init --recursive

if [[ "$gpu_enabled" == true ]]; then
  example_command='python -m fenglish --gpu --direction to-finglish "معاون"'
  torch_mode='GPU-enabled torch'
else
  example_command='python -m fenglish --direction to-finglish "معاون"'
  torch_mode='CPU-only torch'
fi

cat <<EOF

Setup complete.

Installed: $torch_mode

Activate the environment with:
  source .venv/bin/activate

Example:
  $example_command
EOF
