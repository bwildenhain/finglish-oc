# finglish-oc

Best-effort Farsi <-> Finglish transliteration library and CLI.

`to-finglish` prefers a Persian G2P backend when available and falls back to
the built-in heuristic converter otherwise.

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

## Usage

```bash
python -m fenglish --direction to-farsi salam
python -m fenglish --direction to-finglish سلام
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
```
