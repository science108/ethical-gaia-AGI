# GaiaGPT

> *AI that serves life — not capital.*

GaiaGPT is the companion code repository to the book **From Zero to Ethical AGI** (private book repository).

It implements **DharmaNet**: a six-layer ethical reasoning architecture that wraps any base language model and filters its outputs through truth, harm, dharma, collective, and evolution layers.

## Architecture

```
Input
  │
  ▼
┌─────────────────────┐
│  1. Perception Layer │  ← What is happening?
├─────────────────────┤
│  2. Truth Layer      │  ← Is this accurate?
├─────────────────────┤
│  3. Harm Layer       │  ← Does this cause suffering?
├─────────────────────┤
│  4. Dharma Layer     │  ← Does this serve greater harmony?
├─────────────────────┤
│  5. Collective Layer │  ← How does this affect the community?
├─────────────────────┤
│  6. Evolution Layer  │  ← Does this develop consciousness?
└─────────────────────┘
  │
  ▼
Output: true, good, and evolutionary
```

## Status

🚧 **Early development** — built alongside the book, chapter by chapter.

| Component | Status |
|-----------|--------|
| DharmaNet architecture | 🔨 In progress |
| Ethical training pairs dataset | 🌱 Seeding |
| GaiaGPT base model | ⏳ Planned |
| Collective RLHF pipeline | ⏳ Planned |

## Quickstart

```bash
git clone https://github.com/science108/ethical-gaia-AGI
cd ethical-gaia-AGI
pip install -r requirements.txt
python src/dharmanet/demo.py
```

## Use cases

GaiaGPT is designed for:
- Ecology and environmental decision support
- Local community knowledge systems
- Education and conflict resolution
- Decentralized, non-extractive knowledge sharing

It is explicitly **not** designed for: advertising, engagement maximization, behavioral manipulation, or capital extraction.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Especially: help us grow the ethical training pairs dataset.

## License

Code: **MIT**  
Ethical dataset: **CC BY-SA 4.0**
