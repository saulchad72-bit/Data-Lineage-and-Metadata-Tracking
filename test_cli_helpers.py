import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.cli_helpers import resolve_path, ensure_parent

class TestCliHelpers (unittest.TestCase):
    def test_behavior(self):
        with tempfile.TemporaryDirectory() as d:
            target = ensure_parent(Path(d) / 'nested' / 'file.txt')
            self.assertTrue(target.parent.is_dir())
            self.assertTrue(resolve_path('x', d).is_absolute())

if __name__ == "__main__":
    unittest.main()
