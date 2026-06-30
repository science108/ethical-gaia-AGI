# Contributing to GaiaGPT

## What we need most

1. **Ethical training pairs** — see `data/ethical-pairs/` and format in the ebook repo
2. **Layer implementations** — each `Layer` class in `src/dharmanet/layers.py` is a stub. Help implement them.
3. **Evaluation benchmarks** — how do we measure whether DharmaNet is actually working?
4. **Domain-specific datasets** — ecology, local governance, conflict resolution, education

## Code style

- Type hints everywhere
- Docstrings that explain *why*, not just *what*
- No unnecessary dependencies

## Running tests

```bash
pip install -r requirements.txt
python -m pytest tests/
```

## License: MIT
