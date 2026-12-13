import tempfile,unittest
from pathlib import Path
from pipeline import run

ROOT=Path(__file__).resolve().parents[1]
class PipelineTests(unittest.TestCase):
    def test_sample_runs_and_writes_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/'result.json'
            result=run(ROOT/'data'/'sample.csv',output)
            self.assertIsInstance(result,dict)
            self.assertTrue(output.is_file())
            self.assertEqual(result,__import__('json').loads(output.read_text()))

if __name__=='__main__': unittest.main()
