import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.validation import validate_required, duplicate_values

class TestValidation (unittest.TestCase):
    def test_behavior(self):
        self.assertFalse(validate_required({'id': ''}, ['id'])['valid'])
        self.assertEqual(duplicate_values([{'id': 1}, {'id': 1}], 'id'), [1])

if __name__ == "__main__":
    unittest.main()
