# finglish-oc

Best-effort Farsi <-> Finglish transliteration library and CLI.

`to-finglish` prefers a Persian G2P backend when available and falls back to
the built-in heuristic converter otherwise.

## Usage

```bash
python -m fenglish --direction to-farsi salam
python -m fenglish --direction to-finglish سلام
```

## Optional G2P Backend

Install optional dependencies:

```bash
pip install .[g2p]
```

To use `Homo-GE2PE-Persian`, point the package at the downloaded assets:

```bash
export FENGLISH_G2P_MODULE_PATH=/path/to/GE2PE.py
export FENGLISH_G2P_MODEL_PATH=/path/to/homo-ge2pe
python -m fenglish --direction to-finglish "معاون"
```

If the model or dependencies are unavailable, the converter automatically falls
back to the built-in heuristic transliterator.

## Library

```python
from fenglish import Converter

converter = Converter()
converter.to_farsi("aseman abi")
converter.to_finglish("سلام")
```
