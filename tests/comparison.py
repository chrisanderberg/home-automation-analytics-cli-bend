import subprocess
import tempfile
import unittest
from pathlib import Path
from global_ranks import HEADER, ROOT, plain, view


def compare(rows, before='v', after='w', *options):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'e.csv'
        path.write_text(HEADER + rows)
        return subprocess.run([ROOT / 'haa-report', 'compare', path, before, after, *options],
                              text=True, capture_output=True)


class Comparison(unittest.TestCase):
    def test_column_positions_with_long_labels_and_status(self):
        rows = ('界\tdevice,a-long-condition-name,v,0,0,0,0\n'
                'B,z,v,2,2,1,1\nB,z,w,2,2,1,1\n')
        report = view(rows, 'v', '--details')
        self.assertEqual(report.returncode, 0, report.stderr)
        _, header, short, long, details, *entries = report.stdout.splitlines()
        self.assertIn(r'\u754c\tdevice', long)
        self.assertEqual(header.index('z'), short.rindex('1'))
        self.assertEqual(header.index('z'), long.index('absent'))
        paired = compare(rows, 'v', 'w', '--details')
        self.assertEqual(paired.returncode, 0, paired.stderr)
        lines = paired.stdout.splitlines()
        start = next(i for i, line in enumerate(lines) if line.startswith('model  '))
        for heading, records in [(details, entries), (lines[start], lines[start + 1:])]:
            column = heading.index('stationary acceptability')
            self.assertEqual({line[column:].split()[0] for line in records},
                             {'50.000000%', 'unavailable'})

    def test_five_rows(self):
        rows = 'A,c,v,1,1,1,4\nA,c,w,1,1,1,4\nB,c,v,1,1,1,1\nB,c,w,1,1,1,4\nextra,c,v,1,1,0,1\n'
        result = compare(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        for part in ['A / c 1 → 1 unchanged', 'B / c 2 → 1 gained 1 place +30.000000 pp',
                     'extra / c AFTER: absent']:
            self.assertIn(part, plain(result.stdout))

        detailed = compare(rows, 'v', 'w', '--details')
        self.assertEqual(detailed.returncode, 0, detailed.stderr)
        self.assertTrue(plain(detailed.stdout).startswith(plain(result.stdout)))
        self.assertIn('extra c BEFORE v rankable (one-direction) 100.000000% 50.000000% 1 1 0 1', plain(detailed.stdout))
        self.assertIn('extra c AFTER w absent unavailable unavailable', plain(detailed.stdout))
        for options in [(), ('--details',)]:
            grid = view(rows, 'v', *options)
            self.assertIn('A 2\nB 3\nextra 1 (one-direction)', plain(grid.stdout))

        reverse = compare(rows, 'w', 'v')
        self.assertIn('B / c 1 → 2 lost 1 place −30.000000 pp', plain(reverse.stdout))
        without_extra = compare(rows.split('extra,')[0])
        self.assertEqual(plain(result.stdout).split('extra /')[0], plain(without_extra.stdout))

    def test_summary_columns_line_up_for_different_label_widths(self):
        rows = ''.join(f'{model},c,{variant},1,1,1,1\n'
                       for model in ('A', 'long-model-name') for variant in ('v', 'w'))
        result = compare(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        short, long = result.stdout.splitlines()[-2:]
        for field in ('1 → 1', 'unchanged', '0.000000 pp'):
            self.assertEqual(short.index(field), long.index(field))

    def test_summary_distinguishes_slashes_and_flags_each_endpoint(self):
        rows = ''.join(f'{model},{condition},{variant},1,1,{au},{ua}\n'
                       for model, condition in [('a / b', 'c'), ('a', 'b / c')]
                       for variant, au, ua in [('v', 0, 1), ('w', 1, 0)])
        result = compare(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        for identity in (r'a \/ b / c', r'a / b \/ c'):
            self.assertIn(identity + ' 1 → 1 unchanged −100.000000 pp BEFORE: one-direction, AFTER: one-direction',
                          plain(result.stdout))

    def test_change_precedes_rounding(self):
        # Each score rounds to an even millionth at the midpoint.
        # Rounding them separately gives two millionths, but the change is one.
        rows = 'A,c,v,1,1,199999999,1\nA,c,w,1,1,199999997,3\n'
        self.assertIn('+0.000001 pp', compare(rows).stdout)

    def test_web_and_reverse(self):
        rows = ('fixed,evening,v,100,20,3,1\nfixed,occupied,v,100,20,3,1\n'
                'sunset,evening,w,100,20,3,1\nsunset,evening,v,150,25,3,3\n')
        forward = compare(rows)
        self.assertIn('BEFORE v → AFTER w', plain(forward.stdout))
        self.assertIn('Ranks among combinations rankable in both variants.', plain(forward.stdout))
        self.assertIn('sunset / evening 1 → 1 unchanged −23.214286 pp', plain(forward.stdout))
        for condition in ('evening', 'occupied'):
            self.assertIn(f'fixed / {condition} AFTER: absent', plain(forward.stdout))
        self.assertIn('+23.214286 pp', compare(rows, 'w', 'v').stdout)

    def test_web_export_details(self):
        rows = ('fixed,evening,all-models,100,20,3,1\nfixed,occupied,all-models,100,20,3,1\n'
                'sunset,evening,active-only,100,20,3,1\nsunset,evening,all-models,150,25,3,3\n')
        for options in [(), ('--details',)]:
            grid = view(rows, 'all-models', *options)
            self.assertEqual(grid.returncode, 0, grid.stderr)
            self.assertIn('fixed 2 2\nsunset 1 absent', plain(grid.stdout))
            result = compare(rows, 'all-models', 'active-only', *options)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('sunset / evening 1 → 1 unchanged −23.214286 pp', plain(result.stdout))
        for condition in ['evening', 'occupied']:
            self.assertIn(f'fixed {condition} BEFORE all-models rankable 62.500000% 83.333333% 100 20 3 1', plain(result.stdout))
        self.assertIn('sunset evening BEFORE all-models rankable 85.714286% 85.714286% 150 25 3 3', plain(result.stdout))
        self.assertIn('sunset evening AFTER active-only rankable 62.500000% 83.333333% 100 20 3 1', plain(result.stdout))

    def test_unrankable_side_preserves_available_evidence(self):
        result = compare('A,c,v,0,7,2,3\nA,c,w,4,1,1,4\n', 'v', 'w', '--details')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('A / c BEFORE: unrankable (zero acceptable holding time)', plain(result.stdout).splitlines())
        self.assertIn('A c BEFORE v unrankable (zero acceptable holding time) unavailable 0.000000% 0 7 2 3', plain(result.stdout))
        self.assertIn('A c AFTER w rankable 94.117647% 80.000000% 4 1 1 4', plain(result.stdout))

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
        self.assertIn('No shared rankable combinations', plain(result.stdout))
        self.assertIn('BEFORE: unrankable (zero acceptable holding time, zero unacceptable holding time, no transitions) AFTER: absent', plain(result.stdout))
        self.assertIn('B / c BEFORE: absent', plain(result.stdout))
        self.assertIn('No shared rankable combinations', compare('').stdout)
        for left, right in [('v', 'v'), ('v', 'missing'), ('missing', 'w')]:
            self.assertNotEqual(compare(rows, left, right).returncode, 0)


if __name__ == '__main__':
    unittest.main()
