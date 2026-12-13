import tempfile
import unittest
from pathlib import Path
from data_lineage_tracker.reporting import build_summary, render_markdown

class TestReporting (unittest.TestCase):
    def test_behavior(self):
        summary = build_summary([{'status': 'ok'}])
        self.assertIn('Records processed: 1', render_markdown('Demo', summary))

if __name__ == "__main__":
    unittest.main()
