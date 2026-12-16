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

    def test_authorized_visual_counts_are_separate_from_human_flags(self):
        content=FIXTURE+'| BEV được ủy quyền | 14 | 40 |\n| P4 trong lượt BEV | 10 | 10 |\n'
        state=parse_review_summary(content)
        self.assertEqual(state['visual_checked'],14)
        self.assertEqual(sum(state['owners'].values()),16)
        rendered=build_html(dict(weighted=(100,80,70)),dict(MDL=18,LBL=7,SNS=13,PRC=2),state)
        self.assertIn('Đã kiểm BEV bổ sung 10/10 mục P4.',rendered)
        self.assertIn('16/40 phụ trách, 20/40 phản biện',rendered)
        self.assertIn('không ghi thành quan sát Hùng/Hạ',rendered)

    def test_visual_requires_both_scope_counts(self):
        with self.assertRaises(ValueError):
            parse_review_summary(FIXTURE+'| BEV được ủy quyền | 14 | 40 |\n')

    def test_visual_counts_must_fit_total_and_role_scope(self):
        for total,p4 in ((5,10),(41,10),(14,11)):
            text=FIXTURE+f'| BEV được ủy quyền | {total} | 40 |\n| P4 trong lượt BEV | {p4} | 10 |\n'
            with self.subTest(total=total,p4=p4),self.assertRaises(ValueError):
                parse_review_summary(text)

    def test_latest_source_version_is_rendered_without_changing_flags(self):
        text=FIXTURE+'Bản nguồn: Dương1310.\n| BEV được ủy quyền | 14 | 40 |\n| P4 trong lượt BEV | 10 | 10 |\n'
        state=parse_review_summary(text)
        self.assertEqual(state['source_version'],'1310')
        rendered=build_html(dict(weighted=(100,80,70)),dict(MDL=18,LBL=7,SNS=13,PRC=2),state)
        self.assertIn('Cờ bàn giao1310 vẫn riêng: 16/40 phụ trách',rendered)
        self.assertNotIn('Cờ bàn giao0230',rendered)

    def test_reject_duplicate_source_versions(self):
        with self.assertRaises(ValueError):
            parse_review_summary(FIXTURE+'Bản nguồn: Dương1310.\nBản nguồn: Dương0230.\n')


if __name__ == '__main__':
    unittest.main()
