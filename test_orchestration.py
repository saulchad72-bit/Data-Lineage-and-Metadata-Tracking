import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.orchestration import StageTracker

class TestOrchestration (unittest.TestCase):
    def test_behavior(self):
        tracker = StageTracker()
        tracker.start('extract')
        tracker.finish('extract')
        self.assertEqual(tracker.stages['extract']['state'], 'success')

if __name__ == "__main__":
    unittest.main()
