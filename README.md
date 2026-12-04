# BranchPredictor_Engine

Bimodal branch predictor. This is an educational baseline implementation in Python, not a hardware-validated simulator.

## Architecture

Word-aligned PC indexes a power-of-two table of two-bit counters. Outcome increments or decrements the saturating counter.

```mermaid
flowchart LR
 A[Workload or request] --> B[Architecture model]
 B --> C[State or timing result]
```

## Quick start

Requires Python 3.10+; no third-party dependencies.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/BranchPredictor_Engine.git
cd BranchPredictor_Engine
python demo.py
python -m unittest discover -v
```

## Example

```python
from model import Bimodal
p=Bimodal(16)
for outcome in [True,True,False,True]:
    print(p.predict(0x100),outcome)
    p.update(0x100,outcome)
```

## Repository layout

- `model.py`: reference model and public API.
- `demo.py`: executable example; edit inputs to explore behavior.
- `test_model.py`: deterministic reference test.
- `docs/architecture.md`: broader planned architecture and metrics.
- `.github/workflows/tests.yml`: automated unit-test workflow.

## Limitations and future work

No Gshare, TAGE, perceptron or speculative history yet. No benchmark or hardware validation is claimed. The architecture document describes the broader intended scope, not implemented features.
