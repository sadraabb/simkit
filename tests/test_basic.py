from simkit import SimKit


def test_resource_capacity():
    sim = SimKit(seed=42)
    barista = sim.resource("barista", capacity=2)
    assert barista.capacity == 2


def test_record_wait():
    sim = SimKit(seed=42)
    sim.resource("barista", capacity=1)
    sim.record_wait("barista", 3.5)
    assert sim.waits["barista"] == [3.5]