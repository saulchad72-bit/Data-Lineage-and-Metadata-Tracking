import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.transforms import normalize_record, deduplicate_by_key

class TestTransforms (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(normalize_record({' Name ': ' Jane '})['name'], 'Jane')
        rows = [{'id': 'a', 'ts': '1'}, {'id': 'a', 'ts': '2'}]
        self.assertEqual(deduplicate_by_key(rows, 'id', 'ts')[0]['ts'], '2')

if __name__ == "__main__":
    unittest.main()
