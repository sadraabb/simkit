# simkit

A lightweight Python simulation toolkit built on [SimPy](https://simpy.readthedocs.io/) with seedable RNG, wait-time tracking, and [Rich](https://github.com/Textualize/rich) terminal reports.

> Status: v0.1.1 (Work in progress)

## Features

- Simple wrapper around `simpy.Environment` and `simpy.Resource`
- Seedable random number generator (`random.Random`) passed automatically to each process
- Named resource registry with protection against conflicting capacities
- Wait-time recording and automatic summary statistics (`avg`, `max`, `total`)
- Clean, color-coded terminal reports powered by Rich

## Installation

Clone the repository and install in editable mode:

```bash
pip install -e .
```

## Quick Start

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

### Sample Output

```text
╭──────────────────── SimKit Report ────────────────────╮
│ Total time: 28.xx                                     │
╰───────────────────────────────────────────────────────╯
                   Simulation Results
┏━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Resource ┃ Capacity ┃ Avg Wait Time ┃ Total Waits ┃ Max Wait Time ┃
┡━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ barista  │        5 │          0.00 │          12 │          0.00 │
│ cashier  │        1 │         11.11 │          12 │         22.39 │
│ manager  │        1 │          0.00 │           0 │          0.00 │
└──────────┴──────────┴───────────────┴─────────────┴───────────────┘
```

## API Overview

- `SimKit(seed=None)` — creates a simulation environment and an isolated `random.Random(seed)` instance
- `sim.resource(name, capacity=None)` — gets or creates a named `simpy.Resource` (default capacity is `1`; raises `ValueError` if called again with a different capacity)
- `sim.add_process(func, *args, **kwargs)` — registers a generator process with signature `func(env, rng, *args, **kwargs)`
- `sim.record_wait(name, wait_time)` — records a wait-time sample for a resource
- `sim.run(until=None)` — runs the simulation until completion or the specified time
- `sim.show()` — prints the summary panel and color-coded table with Rich

## Running Tests

```bash
pip install pytest
pytest
```

## License

MIT
