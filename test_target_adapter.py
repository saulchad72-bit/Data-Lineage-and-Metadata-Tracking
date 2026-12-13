import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.target_adapter import build_target_record

class TestTargetAdapter (unittest.TestCase):
    def test_behavior(self):
        result = build_target_record({'source_dataset': 'K1', 'target_dataset': 'V'}, 'batch-1')
        self.assertEqual(result['business_key'], 'K1')
        self.assertEqual(result['batch_id'], 'batch-1')

if __name__ == "__main__":
    unittest.main()
