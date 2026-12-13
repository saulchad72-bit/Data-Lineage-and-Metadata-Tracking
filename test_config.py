import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.config import Settings

class TestConfig (unittest.TestCase):
    def test_behavior(self):
        s = Settings.from_mapping({'project_name': 'demo', 'batch_size': 20})
        self.assertEqual(s.batch_size, 20)
        self.assertEqual(s.environment, 'dev')

if __name__ == "__main__":
    unittest.main()
