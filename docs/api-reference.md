# API Reference

## `SimKit`

Imported from `simkit`:

```python
from simkit import SimKit
```

### `SimKit(seed=None)`

Initializes a new simulation instance.

- **Parameters:**
  - `seed` (`int | float | str | bytes | bytearray | None`, optional): Seed passed to an isolated `random.Random(seed)` instance.
- **Attributes:**
  - `env`: The underlying `simpy.Environment`.
  - `rng`: The isolated `random.Random` generator.
  - `resources`: `dict[str, simpy.Resource]` storing named resources.
  - `waits`: `dict[str, list[float]]` storing recorded wait-time samples per resource.

---

### `sim.resource(name, capacity=None)`

Gets an existing named resource or creates a new `simpy.Resource`.

- **Parameters:**
  - `name` (`str`): Unique name of the resource.
  - `capacity` (`int | None`, optional): Capacity for a new resource. Defaults to `1` when omitted.
- **Returns:** `simpy.Resource`
- **Raises:** `ValueError` if `name` already exists and `capacity` is provided with a different value.

---

### `sim.add_process(func, *args, **kwargs)`

Registers a generator function as a SimPy process.

- **Parameters:**
  - `func` (`callable`): Generator function with signature `func(env, rng, *args, **kwargs)`.
  - `*args`, `**kwargs`: Additional arguments forwarded to `func`.
- **Returns:** `simpy.Process`

---

### `sim.record_wait(name, wait_time)`

Records a wait-time sample for a named resource.

- **Parameters:**
  - `name` (`str`): Resource name.
  - `wait_time` (`float`): Wait duration to append.

---

### `sim.run(until=None)`

Runs the simulation until all scheduled events finish or until the given time limit.

- **Parameters:**
  - `until` (`float | simpy.Event | None`, optional): Stop condition passed directly to `env.run(until=until)`.

---

### `sim.show()`

Prints a summary header panel and a color-coded results table using Rich by calling `show_report(self.env.now, self.resources, self.waits)`.

---

## `show_report(env_now, resources, waits)`

Defined in `simkit.report`.

- **Parameters:**
  - `env_now` (`float`): Total elapsed simulation time.
  - `resources` (`dict[str, simpy.Resource]`): Registered resources.
  - `waits` (`dict[str, list[float]]`): Recorded wait times per resource.
- **Output:**
  - A cyan Rich `Panel` displaying `Total time`.
  - A Rich `Table` with columns: `Resource`, `Capacity`, `Avg Wait Time`, `Total Waits`, and `Max Wait Time`.
  - Row colors based on average wait time:
    - `green`: `< 5`
    - `yellow`: `5` to `< 10`
    - `red`: `>= 10`
