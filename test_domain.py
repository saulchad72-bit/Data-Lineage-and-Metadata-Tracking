import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.domain import PROJECT_PROFILE, calculate_domain_metric

class TestDomain (unittest.TestCase):
    def test_behavior(self):
        result = calculate_domain_metric([{'id': 1}, {}])
        self.assertEqual(result['records'], 2)
        self.assertEqual(PROJECT_PROFILE['name'], 'data-lineage-tracker')

if __name__ == "__main__":
    unittest.main()
