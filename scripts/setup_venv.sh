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

has_amd_gpu() {
  command -v rocm-smi >/dev/null 2>&1 || command -v rocminfo >/dev/null 2>&1
}

has_intel_gpu() {
  command -v xpu-smi >/dev/null 2>&1 || command -v intel_gpu_top >/dev/null 2>&1
}

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip

torch_install_cmd=(python -m pip install --index-url https://download.pytorch.org/whl/cpu torch)
gpu_enabled=false
torch_mode='CPU-only torch'

if [[ "$mode" == "gpu" ]]; then
  torch_install_cmd=(python -m pip install torch)
  gpu_enabled=true
  torch_mode='GPU-capable torch'
elif [[ "$mode" == "auto" ]]; then
  if has_nvidia_gpu; then
    torch_install_cmd=(python -m pip install torch)
    gpu_enabled=true
    torch_mode='GPU-capable torch (NVIDIA/CUDA)'
  elif has_amd_gpu; then
    torch_install_cmd=(python -m pip install --index-url https://download.pytorch.org/whl/rocm6.2.4 torch)
    gpu_enabled=true
    torch_mode='GPU-capable torch (AMD/ROCm)'
  elif has_intel_gpu; then
    torch_install_cmd=(python -m pip install --index-url https://download.pytorch.org/whl/xpu torch)
    gpu_enabled=true
    torch_mode='GPU-capable torch (Intel XPU)'
  fi
fi

"${torch_install_cmd[@]}"
python -m pip install -U .[g2p]
git submodule update --init --recursive

if [[ "$gpu_enabled" == true ]]; then
  example_command='python -m fenglish --gpu --direction to-finglish "معاون"'
else
  example_command='python -m fenglish --direction to-finglish "معاون"'
fi

cat <<EOF

Setup complete.

Installed: $torch_mode

Activate the environment with:
  source .venv/bin/activate

Example:
  $example_command
EOF
