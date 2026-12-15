"""Aggregate-only fixtures. Never read a pack, review draft or point data."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_present import build_html, parse_review_summary


FIXTURE = """
| MDL | 10 | 40 | 25,0% |
| LBL | 10 | 40 | 25,0% |
| SNS | 10 | 40 | 25,0% |
| PRC | 10 | 40 | 25,0% |
| P1 | 1 | 10 | 2 | 10 |
| P2 | 3 | 10 | 4 | 10 |
| P3 | 5 | 10 | 6 | 10 |
| P4 | 7 | 10 | 8 | 10 |
"""


class PresentationTests(unittest.TestCase):
    def test_parse_keeps_owner_and_peer_counts_separate(self):
        result = parse_review_summary(FIXTURE)
        self.assertEqual(sum(result['owners'].values()), 16)
        self.assertEqual(sum(result['peer_flags_by_owner'].values()), 20)
        self.assertEqual(result['causes'], dict.fromkeys(('MDL', 'LBL', 'SNS', 'PRC'), 10))

    def test_reject_wrong_cause_total(self):
        with self.assertRaises(ValueError):
            parse_review_summary(FIXTURE.replace('| MDL | 10 |', '| MDL | 11 |'))

    def test_reject_missing_or_duplicate_cause(self):
        for content in (FIXTURE.replace('| PRC |', '| MDL |'),
                        FIXTURE + '| MDL | 0 | 40 | 0% |\n'):
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_review_summary(content)

    def test_reject_missing_or_duplicate_role(self):
        for content in (FIXTURE.replace('| P4 |', '| P3 |'),
                        FIXTURE + '| P4 | 0 | 10 | 0 | 10 |\n'):
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_review_summary(content)

    def test_reject_out_of_range_flags(self):
        for content in (FIXTURE.replace('| P1 | 1 |', '| P1 | 11 |'),
                        FIXTURE.replace('| 2 | 10 |', '| 12 | 10 |')):
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_review_summary(content)

    def test_current_snapshot_overrides_historical_counts_without_claiming_completion(self):
        state = parse_review_summary(FIXTURE)
        historical = dict(MDL=18, LBL=7, SNS=13, PRC=2)
        content = build_html(dict(weighted=(100,80,70)), historical, state)
        slide = content.split('<section class="slide">')[4].split('</section>')[0]
        self.assertIn('Phụ trách 16/40', slide)
        self.assertIn('20/40 cờ phản biện', slide)
        self.assertIn('<td>LBL</td><td>10/40</td>', slide)
        self.assertNotIn('<td>LBL</td><td>7/40</td>', slide)
        self.assertIn('cờ không ghi danh tính', slide)
        self.assertIn('chưa có quan sát được chấp nhận', slide)


if __name__ == '__main__':
    unittest.main()
