import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.monitoring import classify_status, health_payload

class TestMonitoring (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(classify_status(False, 12, 10), 'sla_breach')
        self.assertEqual(health_payload('worker', 'ok')['status'], 'ok')

if __name__ == "__main__":
    unittest.main()
