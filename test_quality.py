import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.quality import profile_quality

class TestQuality (unittest.TestCase):
    def test_behavior(self):
        result = profile_quality([{'id': '1'}, {'id': ''}], ['id'], 'id')
        self.assertEqual(result['total'], 2)
        self.assertIsNotNone(result['quality_pct'])

if __name__ == "__main__":
    unittest.main()
