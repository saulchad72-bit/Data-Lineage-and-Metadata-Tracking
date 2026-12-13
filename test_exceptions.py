import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.exceptions import DataContractError

class TestExceptions (unittest.TestCase):
    def test_behavior(self):
        with self.assertRaises(DataContractError):
            raise DataContractError('missing:id')

if __name__ == "__main__":
    unittest.main()
