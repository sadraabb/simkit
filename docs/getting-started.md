# Getting Started

## Requirements

- Python `>= 3.9`
- `simpy >= 4.0` (installed automatically)
- `rich >= 13.0` (installed automatically)

## Installation

From the root directory of the repository (where `pyproject.toml` lives):

```bash
pip install -e .
```

## Your First Simulation

Create a `main.py` file and run a simple cafe simulation:

```python
from simkit import SimKit

sim = SimKit(seed=42)

barista = sim.resource("barista", capacity=5)
cashier = sim.resource("cashier", capacity=1)
manager = sim.resource("manager", capacity=1)


def customer(env, rng, name):
    start_cash = env.now
    with cashier.request() as req:
        yield req
        sim.record_wait("cashier", env.now - start_cash)
        yield env.timeout(rng.uniform(1, 3))

    start_bar = env.now
    with barista.request() as req:
        yield req
        sim.record_wait("barista", env.now - start_bar)
        yield env.timeout(rng.uniform(2, 5))


for i in range(12):
    sim.add_process(customer, f"Customer {i + 1}")

sim.run()
sim.show()
```

Run it with:

```bash
python main.py
```

## Reproducibility

Pass a fixed integer `seed` to `SimKit(seed=42)` so every run produces the exact same random numbers and results.

## Running Tests

Install `pytest` and run the test suite from the project root:

```bash
pip install pytest
pytest
```
