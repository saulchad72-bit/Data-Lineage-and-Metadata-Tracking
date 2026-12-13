import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.io import write_json, read_json

class TestIo (unittest.TestCase):
    def test_behavior(self):
        with tempfile.TemporaryDirectory() as d:
            path = write_json(Path(d) / 'out.json', {'ok': True})
            self.assertEqual(read_json(path), {'ok': True})

if __name__ == "__main__":
    unittest.main()
