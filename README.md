# finglish-oc

Best-effort Farsi <-> Finglish transliteration library and CLI.

## Usage

```bash
python -m fenglish --direction to-farsi salam
python -m fenglish --direction to-finglish سلام
```

## Library

```python
from fenglish import Converter

converter = Converter()
converter.to_farsi("aseman abi")
converter.to_finglish("سلام")
```
