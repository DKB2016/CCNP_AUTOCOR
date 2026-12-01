"""Decoded telemetry exercise; no network access."""
import math
import unittest

class Collector:
    def __init__(self):
        self.previous = {}

    def ingest(self, device, interface, timestamp, octets):
        if not isinstance(device, str) or not device or not isinstance(interface, str) or not interface:
            raise ValueError("invalid identity")
        if type(timestamp) not in (int, float) or not math.isfinite(timestamp) or timestamp < 0:
            raise ValueError("invalid timestamp")
        if type(octets) is not int or not 0 <= octets < 2**64:
            raise ValueError("invalid counter")
        key = (device, interface)
        old = self.previous.get(key)
        if old and timestamp <= old[0]:
            return "stale"
        self.previous[key] = (timestamp, octets)
        if old is None:
            return "baseline"
        if octets < old[1]:
            return "reset"
        return 8 * (octets - old[1]) / (timestamp - old[0])

class TestCollector(unittest.TestCase):
    def setUp(self):
        self.c = Collector()
        self.c.ingest("R1", "Gi1", 10, 100)

    def test_rate(self):
        self.assertEqual(self.c.ingest("R1", "Gi1", 20, 200), 80)

    def test_stale(self):
        self.assertEqual(self.c.ingest("R1", "Gi1", 9, 999), "stale")
        self.assertEqual(self.c.ingest("R1", "Gi1", 20, 200), 80)

    def test_reset(self):
        self.assertEqual(self.c.ingest("R1", "Gi1", 20, 5), "reset")
        self.assertEqual(self.c.ingest("R1", "Gi1", 30, 55), 40)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            self.c.ingest("R1", "Gi1", 20, -1)
        self.assertEqual(self.c.ingest("R1", "Gi1", 20, 200), 80)

    def test_identity(self):
        self.assertEqual(self.c.ingest("R1", "Gi2", 20, 500), "baseline")

    def test_duplicate(self):
        self.assertEqual(self.c.ingest("R1", "Gi1", 10, 200), "stale")

if __name__ == "__main__":
    collector = Collector()
    for timestamp, octets in [(10,100),(20,200),(15,150),(30,5),(40,55)]:
        result = collector.ingest("R1", "Gi1", timestamp, octets)
        print(f"{result:.1f} bps" if isinstance(result, float) else result)
