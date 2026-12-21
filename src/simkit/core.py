import simpy
import random as rd
from .report import show_report


class SimKit:
    """Lightweight wrapper around SimPy for running simulations and tracking wait times."""

    def __init__(self, seed=None):
        """Initialize the simulation environment, RNG, and storage dictionaries."""
        self.env = simpy.Environment()
        self.rng = rd.Random(seed)
        self.resources = {}  # Stores created SimPy resources by name
        self.waits = {}      # Stores recorded wait times per resource name

    def run(self, until=None):
        """Run the simulation until all events finish or the given time limit."""
        self.env.run(until=until)

    def add_process(self, func, *args, **kwargs):
        """Register a process function, passing env and rng as the first two arguments."""
        return self.env.process(func(self.env, self.rng, *args, **kwargs))

    def resource(self, name, capacity=None):
        """Get an existing resource or create a new one with the given capacity (default: 1)."""
        if name not in self.resources:
            cap = 1 if capacity is None else capacity
            self.resources[name] = simpy.Resource(self.env, capacity=cap)
            self.waits[name] = []
        elif capacity is not None and self.resources[name].capacity != capacity:
            raise ValueError(f"Resource '{name}' already exists with a different capacity.")
        return self.resources[name]

    def record_wait(self, name, wait_time):
        """Record a wait time sample for the specified resource."""
        if name not in self.waits:
            self.waits[name] = []
        self.waits[name].append(wait_time)

    def show(self):
        """Display the simulation summary report using Rich."""
        show_report(self.env.now, self.resources, self.waits)