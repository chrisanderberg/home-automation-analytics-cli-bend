import subprocess
import tempfile
import unittest
from pathlib import Path
from global_ranks import HEADER, ROOT


def compare(rows, before='v', after='w'):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'e.csv'
        path.write_text(HEADER + rows)
        return subprocess.run([ROOT / 'haa-report', 'compare', path, before, after],
                              text=True, capture_output=True)


class Comparison(unittest.TestCase):
    def test_five_rows(self):
        rows = 'A,c,v,1,1,1,4\nA,c,w,1,1,1,4\nB,c,v,1,1,1,1\nB,c,w,1,1,1,4\nextra,c,v,1,1,0,1\n'
        result = compare(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        for part in ['A / c\t1 → 1\tunchanged', 'B / c\t2 → 1\tgained 1 place\t+30.000000 pp',
                     'extra / c\tAFTER: absent']:
            self.assertIn(part, result.stdout)

        reverse = compare(rows, 'w', 'v')
        self.assertIn('B / c\t1 → 2\tlost 1 place\t−30.000000 pp', reverse.stdout)
        without_extra = compare(rows.split('extra,')[0])
        self.assertEqual(result.stdout.split('extra /')[0], without_extra.stdout)

    def test_change_precedes_rounding(self):
        # Each score rounds to an even millionth at the midpoint.
        # Rounding them separately gives two millionths, but the change is one.
        rows = 'A,c,v,1,1,199999999,1\nA,c,w,1,1,199999997,3\n'
        self.assertIn('+0.000001 pp', compare(rows).stdout)

    def test_web_and_reverse(self):
        rows = ('fixed,evening,v,100,20,3,1\nfixed,occupied,v,100,20,3,1\n'
                'sunset,evening,w,100,20,3,1\nsunset,evening,v,150,25,3,3\n')
        forward = compare(rows)
        self.assertIn('BEFORE v → AFTER w', forward.stdout)
        self.assertIn('Ranks among combinations rankable in both variants.', forward.stdout)
        self.assertIn('sunset / evening\t1 → 1\tunchanged\t−23.214286 pp', forward.stdout)
        for condition in ('evening', 'occupied'):
            self.assertIn(f'fixed / {condition}\tAFTER: absent', forward.stdout)
        self.assertIn('+23.214286 pp', compare(rows, 'w', 'v').stdout)

    def test_full_range_and_ties_to_even(self):
        m = 9223372036854775807
        rows = f'A,c,v,{m},{m},{m},{m}\nA,c,w,{m},{m},0,{m}\n'
        self.assertIn('+50.000000 pp', compare(rows).stdout)
        self.assertIn('−50.000000 pp', compare(rows, 'w', 'v').stdout)
        rows = 'A,c,v,1,1,1,0\nA,c,w,1,1,199999999,1\n'
        self.assertIn('+0.000000 pp', compare(rows).stdout)

    def test_exclusions_empty_and_invalid(self):
        rows = 'A,c,v,0,0,0,0\nB,c,w,1,1,1,0\n'
        result = compare(rows)
        self.assertIn('No shared rankable combinations', result.stdout)
        self.assertIn('BEFORE: unrankable (zero acceptable holding time, zero unacceptable holding time, no transitions)\tAFTER: absent', result.stdout)
        self.assertIn('B / c\tBEFORE: absent', result.stdout)
        self.assertIn('No shared rankable combinations', compare('').stdout)
        for left, right in [('v', 'v'), ('v', 'missing'), ('missing', 'w')]:
            self.assertNotEqual(compare(rows, left, right).returncode, 0)


if __name__ == '__main__':
    unittest.main()
