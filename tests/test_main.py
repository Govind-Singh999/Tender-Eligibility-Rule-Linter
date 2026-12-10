import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=json.loads((ROOT/'examples/input.json').read_text())
class Tests(unittest.TestCase):
    def test_result_1(self):
        self.assertEqual(analyze(FIXTURE)['valid'],True)
    def test_result_2(self):
        self.assertEqual(analyze(FIXTURE)['topological_order'],['registration', 'insurance', 'bid'])
    def test_invalid_1(self):
        with self.assertRaises(ValueError): analyze({'rules': [{'id': 'x', 'requires': []}, {'id': 'x', 'requires': []}]})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): analyze({'rules': [{'id': 'x', 'requires': ['y', 'y']}]})
    def test_invalid_3(self):
        with self.assertRaises(ValueError): analyze({'rules': [{'id': '', 'requires': []}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): analyze({})
    def test_cli(self):
        r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(ROOT/'examples/input.json')],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),analyze(FIXTURE))
    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.json';p.write_text('{')
            r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertFalse(r.stdout)
    def test_edge_1(self):
        self.assertEqual(analyze({'rules': [{'id': 'a', 'requires': ['b']}, {'id': 'b', 'requires': ['a']}, {'id': 'c', 'requires': ['a']}]})['cycle_or_dependent_rules'],['a', 'b', 'c'])
    def test_edge_2(self):
        self.assertEqual(analyze({'rules': [{'id': 'a', 'requires': ['missing']}]})['unknown_references'],[['a', 'missing']])
