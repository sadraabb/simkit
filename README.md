# SimKit

A lightweight Python simulation toolkit built on [SimPy](https://simpy.readthedocs.io/) with seedable RNG, wait-time tracking, occasion-based scaling, and [Rich](https://github.com/Textualize/rich) terminal reports.

> Status: v0.2.0

## Features

- Simple wrapper around `simpy.Environment` and `simpy.Resource`
- Seedable random number generator (`random.Random`) passed automatically to each process
- Named resource registry with protection against conflicting capacities
- Wait-time recording and automatic summary statistics (`avg`, `max`, `total`)
- `Occasion` helper to scale customer counts and service times for busy events (e.g. Black Friday)
- Clean, color-coded terminal reports powered by Rich

## Installation

```bash
pip install py-simkit
```

Or, from a clone of the repository:

```bash
pip install -e .
```

## Quick Start

### Basic simulation

```python
from simkit import SimKit

sim = SimKit(seed=42)

barista = sim.resource("barista", capacity=5)
cashier = sim.resource("cashier", capacity=1)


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

### Sales occasions

```python
from simkit import SimKit, Occasion


def run_scenario(occasion, base_customers=10, capacity=2):
    sim = SimKit(seed=42)
    cashier = sim.resource("cashier", capacity=capacity)

    def customer(env, rng, name):
        start = env.now
        with cashier.request() as req:
            yield req
            sim.record_wait("cashier", env.now - start)
            yield env.timeout(occasion.scale_service_time(rng.uniform(2, 4)))

    for i in range(occasion.scale_count(base_customers)):
        sim.add_process(customer, f"Customer {i + 1}")

    print(f"\n--- {occasion.name} ---")
    sim.run()
    sim.show()


run_scenario(Occasion("Normal Day"))
run_scenario(Occasion("Black Friday", arrival_multiplier=3.0, service_multiplier=1.2))
```

### Sample Output

```text
--- Black Friday ---
╭──────────────────────── SimKit Report ────────────────────────╮
│ Total time: 51.61                                             │
╰───────────────────────────────────────────────────────────────╯
                     Simulation Results
┏━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Resource ┃ Capacity ┃ Avg Wait Time ┃ Total Waits ┃ Max Wait Time ┃
┡━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ cashier  │        2 │         23.51 │          30 │         47.76 │
└──────────┴──────────┴───────────────┴─────────────┴───────────────┘
```

## API Overview

### `SimKit`

- `SimKit(seed=None)` — creates a simulation environment and an isolated `random.Random(seed)` instance
- `sim.resource(name, capacity=None)` — gets or creates a named `simpy.Resource` (default capacity is `1`; raises `ValueError` if called again with a different capacity)
- `sim.add_process(func, *args, **kwargs)` — registers a generator process with signature `func(env, rng, *args, **kwargs)`
- `sim.record_wait(name, wait_time)` — records a wait-time sample for a resource
- `sim.run(until=None)` — runs the simulation until completion or the specified time
- `sim.show()` — prints the summary panel and color-coded table with Rich

### `Occasion`

- `Occasion(name, arrival_multiplier=1.0, service_multiplier=1.0)` — represents a sales event; raises `ValueError` if a multiplier is not greater than `0`
- `occasion.scale_count(count)` — returns `round(count * arrival_multiplier)`
- `occasion.scale_service_time(service_time)` — returns `service_time * service_multiplier`

## Running Tests

```bash
pip install pytest
pytest
```

## License

MIT
