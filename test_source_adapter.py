import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.source_adapter import parse_source_record

class TestSourceAdapter (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(parse_source_record({'source_dataset': 'K1'})['source_dataset'], 'K1')
        with self.assertRaises(ValueError): parse_source_record({'source_dataset': ''})

if __name__ == "__main__":
    unittest.main()
