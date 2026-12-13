import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.contracts import validate_contract
from data_lineage_tracker.exceptions import DataContractError

class TestContracts (unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(validate_contract({'id': '1', 'state': 'ok'}, {'required': ['id'], 'enum': {'state': ['ok']}}))
        with self.assertRaises(DataContractError): validate_contract({}, {'required': ['id']})

if __name__ == "__main__":
    unittest.main()
