import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import load_roster, merge_ranges, to_minutes, uncovered_hours


class TestHelpdeskShiftCoveragePlanner(unittest.TestCase):
    def test_full_day_coverage(self):
        self.assertEqual(uncovered_hours([(480, 1200)]), [])

    def test_gap_between_shifts(self):
        missing = uncovered_hours([(480, 720), (780, 1200)])
        self.assertEqual(missing, [12])

    def test_no_shifts_means_all_hours_uncovered(self):
        self.assertEqual(len(uncovered_hours([])), 12)

    def test_partial_hour_shift_does_not_cover(self):
        # 08:30 start leaves the 08:00-09:00 hour uncovered
        missing = uncovered_hours([(510, 1200)])
        self.assertEqual(missing, [8])

    def test_merge_ranges_groups_adjacent_hours(self):
        self.assertEqual(merge_ranges([8, 12, 13, 14]), [[8, 9], [12, 15]])

    def test_merge_ranges_empty(self):
        self.assertEqual(merge_ranges([]), [])

    def test_to_minutes(self):
        self.assertEqual(to_minutes("08:00"), 480)
        self.assertEqual(to_minutes("17:30"), 1050)

    def test_load_roster_reads_sample(self):
        shifts = load_roster(os.path.join(os.path.dirname(__file__),
                                          "sample-roster.csv"))
        self.assertEqual(len(shifts["Monday"]), 3)
        self.assertEqual(shifts["Thursday"], [(480, 1200)])


if __name__ == "__main__":
    unittest.main()
