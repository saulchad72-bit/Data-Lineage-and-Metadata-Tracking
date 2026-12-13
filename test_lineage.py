import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.lineage import downstream_nodes

class TestLineage (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(downstream_nodes([('raw','stage'), ('stage','mart')], 'raw'), ['mart', 'stage'])

if __name__ == "__main__":
    unittest.main()
