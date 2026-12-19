# PRISM | AI FinOps Intelligence

![Python](https://img.shields.io/badge/Python-3.11%2B-0d9488) ![Status](https://img.shields.io/badge/status-prototype-0d9488)

> WS Engineering Lab — Enterprise intelligence, engineered.

Calculate token-based inference costs, forecast spending and flag projected budget overruns.

## Current implementation

Deterministic Python prototype; no LLM or production integration yet.

## Quick start

Python 3.11+, standard library only.

```python
from engine import estimate
print(estimate(1000000, 1000000, "2", "8", 10, 30, "25"))
```

Run tests: `python -m unittest -v`.

## Architecture

```mermaid
flowchart LR
 A[Synthetic input] --> B[Validation and analytical engine]
 B --> C[Structured findings]
 C --> D[Human review]
```

## Functional specification

Rates are USD per million tokens. Cost = weighted token usage / 1,000,000. Forecast = cost × month days / elapsed days. Flag when forecast exceeds budget. Rates are synthetic; forecast assumes constant consumption and excludes other infrastructure charges.

## Roadmap

Usage ingestion → provider pricing catalog → anomaly detection → optimization → value measurement → agent orchestration.

## Project independence

Independent code and synthetic data only. See [WS Engineering Lab](https://github.com/Blass2000).
