# SimKit Documentation

Welcome to the documentation for **SimKit** — a lightweight Python simulation toolkit built on [SimPy](https://simpy.readthedocs.io/) with seedable RNG, wait-time tracking, and [Rich](https://github.com/Textualize/rich) terminal reports.

## Contents

- [Getting Started](getting-started.md) — Install `simkit`, run your first simulation, and execute tests.
- [API Reference](api-reference.md) — Detailed reference for `SimKit` and `show_report`.
- [Publishing Guide](publishing.md) — Publish new releases automatically to PyPI via GitHub Actions.

## Project Structure

```text
simkit/
├── pyproject.toml
├── README.md
├── main.py
├── docs/
│   ├── index.md
│   ├── getting-started.md
│   ├── api-reference.md
│   └── publishing.md
├── src/
│   └── simkit/
│       ├── __init__.py
│       ├── core.py
│       └── report.py
└── tests/
    └── test_basic.py
```

## Status

Current version: **`0.1.0`** (Work in progress).
