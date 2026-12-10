import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADER = ('model,condition,variant,acceptable_holding_ms,unacceptable_holding_ms,'
          'acceptable_to_unacceptable_transitions,unacceptable_to_acceptable_transitions\n')


def plain(output):
    return re.sub(r'[^\S\n]+', ' ', output)


def view(rows, variant='v', *options):
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / 'evidence.csv'
        source.write_text(HEADER + rows)
        return subprocess.run([ROOT / 'haa-report', 'view', source, variant, *options],
                              text=True, capture_output=True)


class GlobalRanks(unittest.TestCase):
    def test_shared_first_skips_second(self):
        result = view('A,c,v,1,1,1,4\nB,c,v,2,1,1,2\nC,c,v,1,1,1,1\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(plain(result.stdout).splitlines(), [
            'Global ranks within this variant', 'model c', 'A 1', 'B 1', 'C 3'])

    def test_boundary_spaces_remain_visible_after_padding(self):
        result = view('A,c,v,1,1,1,1\nA ,c,v,1,1,1,1\n A,c,v,1,1,1,1\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(plain(result.stdout).splitlines()[2:], [r'\x20A 1', 'A 1', r'A\x20 1'])

    def test_web_light_color_export(self):
        result = view('fixed,evening,all-models,100,20,3,1\n'
                      'fixed,occupied,all-models,100,20,3,1\n'
                      'sunset,evening,active-only,100,20,3,1\n'
                      'sunset,evening,all-models,150,25,3,3\n', 'all-models')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('model evening occupied\nfixed 2 2\nsunset 1 absent', plain(result.stdout))

    def test_web_details(self):
        result = view('fixed,evening,v,100,20,3,1\n', 'v', '--details')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('fixed evening 1 62.500000% 83.333333% 100 20 3 1', plain(result.stdout))
        self.assertIn('acceptable_to_unacceptable_transitions unacceptable_to_acceptable_transitions', plain(result.stdout))

    def test_detail_rounding_and_zero_duration(self):
        result = view('even,c,v,1,511,1,1\nodd,c,v,3,509,1,1\nempty,c,v,0,0,0,0\n',
                      'v', '--details')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('even c 2 0.195312% 0.195312%', plain(result.stdout))
        self.assertIn('odd c 1 0.585938% 0.585938%', plain(result.stdout))
        self.assertIn('empty c unrankable (zero acceptable holding time, zero unacceptable holding time, no transitions)'
                      ' unavailable unavailable 0 0 0 0', plain(result.stdout))

    def test_full_range_scores_round_alike(self):
        m = 9223372036854775807
        result = view(f'A,c,v,{m},{m},{m},{m}\nB,c,v,{m},{m-1},{m},{m}\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('A 2\nB 1', plain(result.stdout))

    def test_sparse_evidence(self):
        result = view('top,c,v,1,1,0,1\nzero,c,v,1,1,1,0\nnone,c,v,0,0,0,0\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected in ['top 1 (one-direction)', 'zero 2 (one-direction)',
                         'none unrankable (zero acceptable holding time, zero unacceptable holding time, no transitions)']:
            self.assertIn(expected, plain(result.stdout))

    def test_header_only(self):
        result = view('')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('No evidence', plain(result.stdout))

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
