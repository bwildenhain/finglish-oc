# finglish-oc

Best-effort Farsi <-> Finglish transliteration library and CLI.

Copyright (c) 2026 Benedikt Wildenhain <benedikt.wildenhain@hs-bochum.de>

This repository's own code is dual-licensed under EUPL-1.2 or MIT. Third-party
code, models, and source-derived data remain under their own licenses or
provenance status. See `LICENSE`, `LICENSE-MIT`, and `THIRD_PARTY_LICENSES.md`.

The primary location of this repository is currently
https://gitlab-ce.hs-bochum.de/bwildenhain/finglish-oc/.

`to-finglish` prefers a Persian G2P backend when available and falls back to
the built-in heuristic converter otherwise.

Numeric spans are preserved as western digits, so `۱۴۰۳` becomes `1403` rather
than being verbalized.

The repository includes `Homo-GE2PE-Persian` as a git submodule, so the model
code and bundled archives ship with the repo instead of being downloaded
separately.

## Setup With venv

Create a local virtual environment with `venv`:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Or run the bundled setup script:

```bash
./scripts/setup_venv.sh
```

The setup script auto-detects supported GPU environments and installs a
matching `torch` build when possible:

- NVIDIA via `nvidia-smi`
- AMD/ROCm via `rocm-smi` or `rocminfo`
- Intel XPU via `xpu-smi` or `intel_gpu_top`

You can still force the mode:

```bash
./scripts/setup_venv.sh --gpu
./scripts/setup_venv.sh --cpu
```

## Usage

```bash
python -m fenglish --direction to-farsi salam
python -m fenglish --direction to-finglish سلام
python -m fenglish --gpu --direction to-finglish "معاون"
```

## Optional G2P Backend

Initialize the submodule after cloning:

```bash
git submodule update --init --recursive
```

Install CPU-only PyTorch first, then the optional G2P dependencies:

```bash
pip install --index-url https://download.pytorch.org/whl/cpu torch
pip install .[g2p]
```

`torch` is installed separately on purpose so the project uses the CPU-only
PyTorch wheels instead of a GPU build.

If you want a GPU-enabled install instead, install `torch` from the default
index for NVIDIA, the ROCm index for AMD, or the XPU index for Intel, then
enable GPU at runtime with `--gpu` or `Converter(use_gpu=True)`:

```bash
pip install torch
# or: pip install --index-url https://download.pytorch.org/whl/rocm6.2.4 torch
# or: pip install --index-url https://download.pytorch.org/whl/xpu torch
pip install .[g2p]
python -m fenglish --gpu --direction to-finglish "معاون"
```

The runtime uses whatever backend your PyTorch build exposes:

- `cuda` for NVIDIA and ROCm-enabled AMD builds
- `xpu` for Intel XPU builds

If you installed `.[g2p]` before this fix, refresh the environment with:

```bash
pip install -U nltk
pip install -U .[g2p]
```

By default, the converter auto-discovers the bundled submodule and extracts the
required runtime files into `.g2p_runtime/` on first use.

Manual overrides are still supported:

```bash
export FENGLISH_G2P_MODULE_PATH=/path/to/GE2PE.py
export FENGLISH_G2P_MODEL_PATH=/path/to/homo-ge2pe
python -m fenglish --direction to-finglish "معاون"
```

If the model dependencies are unavailable, or if the submodule is not
initialized, the converter automatically falls back to the built-in heuristic
transliterator.

## Library

```python
from fenglish import Converter

converter = Converter()
converter.to_farsi("aseman abi")
converter.to_finglish("سلام")

gpu_converter = Converter(use_gpu=True)
gpu_converter.to_finglish("معاون")
```

## Licensing

- Project code: EUPL-1.2 or MIT
- Third-party notices and provenance: `THIRD_PARTY_LICENSES.md`
- AI assistance notice: `NOTICE.md`
