import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.logging_config import get_logger

class TestLogging (unittest.TestCase):
    def test_behavior(self):
        logger = get_logger('portfolio.test')
        self.assertEqual(logger.name, 'portfolio.test')

if __name__ == "__main__":
    unittest.main()
