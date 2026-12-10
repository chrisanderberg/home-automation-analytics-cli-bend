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


if __name__ == '__main__':
    unittest.main()
