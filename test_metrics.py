import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.metrics import safe_ratio, count_by

class TestMetrics (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(safe_ratio(1, 4, 100), 25)
        self.assertIsNone(safe_ratio(1, 0))
        self.assertEqual(count_by([{'s':'ok'}], 's'), {'ok': 1})

if __name__ == "__main__":
    unittest.main()
