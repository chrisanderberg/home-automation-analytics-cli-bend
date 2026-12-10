import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADER = ('model,condition,variant,acceptable_holding_ms,unacceptable_holding_ms,'
          'acceptable_to_unacceptable_transitions,unacceptable_to_acceptable_transitions\n')


def view(rows, variant='v'):
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / 'evidence.csv'
        source.write_text(HEADER + rows)
        return subprocess.run([ROOT / 'haa-report', 'view', source, variant],
                              text=True, capture_output=True)


class GlobalRanks(unittest.TestCase):
    def test_shared_first_skips_second(self):
        result = view('A,c,v,1,1,1,4\nB,c,v,2,1,1,2\nC,c,v,1,1,1,1\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            'Global ranks within this variant', 'model\tc', 'A\t1', 'B\t1', 'C\t3'])

    def test_web_light_color_export(self):
        result = view('fixed,evening,all-models,100,20,3,1\n'
                      'fixed,occupied,all-models,100,20,3,1\n'
                      'sunset,evening,active-only,100,20,3,1\n'
                      'sunset,evening,all-models,150,25,3,3\n', 'all-models')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('model\tevening\toccupied\nfixed\t2\t2\nsunset\t1\tabsent', result.stdout)

    def test_full_range_scores_round_alike(self):
        m = 9223372036854775807
        result = view(f'A,c,v,{m},{m},{m},{m}\nB,c,v,{m},{m-1},{m},{m}\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('A\t2\nB\t1', result.stdout)

    def test_sparse_evidence(self):
        result = view('top,c,v,1,1,0,1\nzero,c,v,1,1,1,0\nnone,c,v,0,0,0,0\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected in ['top\t1 (one-direction)', 'zero\t2 (one-direction)',
                         'none\tunrankable (zero acceptable holding time, zero unacceptable holding time, no transitions)']:
            self.assertIn(expected, result.stdout)

    def test_header_only(self):
        result = view('')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('No evidence', result.stdout)

    def test_input_errors(self):
        row = 'A,c,v,1,1,1,1\n'
        for bad in [row * 2, row.replace(',v,', ',other,'), row.replace('1', '-1'),
                    row.replace('1', '9223372036854775808'), 'A,c,v,1\n', '"open quote']:
            with self.subTest(bad=bad):
                result = view(bad)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('Error:', result.stderr)


if __name__ == '__main__':
    unittest.main()
