import math
import unittest
from fractions import Fraction

from premo_lab import (
    GAIN_PP, TIME_CUT, REAL_RATE, rounded_rate_matches,
    smallest_denominator, smallest_equal_task_denominator, wilson,
    gain_readings, max_base_percent, time_ratio, speedup,
    successes_per_time, per_arm_n_for_gain, diff_halfwidth_pp,
    worst_task_floor_mean, worst_task_equal_trials,
)


class TestPremoLab(unittest.TestCase):
    def test_headline_constants(self):
        self.assertEqual(GAIN_PP, Fraction(44, 5))
        self.assertEqual(TIME_CUT, Fraction(27, 50))
        self.assertEqual(REAL_RATE, Fraction(933, 1000))

    def test_smallest_denominator_93_3(self):
        self.assertEqual(smallest_denominator(933), (14, 15))

    def test_smallest_equal_four_tasks(self):
        # 15 trial/task -> 56/60; không có tổng chia hết cho 4 nào nhỏ hơn
        self.assertEqual(smallest_equal_task_denominator(933, 4), (56, 60))

    def test_rounding_interval_edges(self):
        self.assertTrue(rounded_rate_matches(14, 15, 933))
        self.assertFalse(rounded_rate_matches(13, 15, 933))
        self.assertFalse(rounded_rate_matches(15, 15, 933))

    def test_wilson_widens_at_small_n(self):
        lo15, hi15 = wilson(14, 15)
        lo60, hi60 = wilson(56, 60)
        self.assertAlmostEqual(lo15 * 100, 70.2, delta=0.2)
        self.assertAlmostEqual(hi15 * 100, 98.8, delta=0.2)
        self.assertAlmostEqual(lo60 * 100, 84.1, delta=0.2)
        self.assertLess(hi60 - lo60, hi15 - lo15)

    def test_gain_readings_base_80(self):
        r = gain_readings(80)
        self.assertEqual(r["new"], Fraction(444, 5))  # 88,8
        self.assertEqual(r["relative_gain_pct"], Fraction(11))
        self.assertEqual(r["failure_cut_pct"], Fraction(44))

    def test_gain_readings_base_50_symmetric(self):
        r = gain_readings(50)
        self.assertEqual(r["relative_gain_pct"], Fraction(88, 5))   # 17,6
        self.assertEqual(r["failure_cut_pct"], Fraction(88, 5))

    def test_gain_readings_base_90(self):
        r = gain_readings(90)
        self.assertEqual(r["failure_cut_pct"], Fraction(88))

    def test_max_base(self):
        self.assertEqual(max_base_percent(), Fraction(456, 5))  # 91,2
        with self.assertRaises(ValueError):
            gain_readings(95)

    def test_time_ratio_and_speedup(self):
        self.assertEqual(time_ratio(), Fraction(23, 50))  # 0,46
        self.assertEqual(speedup(), Fraction(50, 23))
        self.assertAlmostEqual(float(speedup()), 2.174, places=3)

    def test_successes_per_time_illustration(self):
        r = successes_per_time(80)
        # (88,8/0,46) / 80 = 2,413...
        self.assertAlmostEqual(float(r["ratio"]), 2.413, places=3)
        r50 = successes_per_time(50)
        self.assertAlmostEqual(float(r50["ratio"]), 2.557, places=3)

    def test_per_arm_n(self):
        self.assertEqual(math.ceil(per_arm_n_for_gain(0.8)), 263)
        self.assertEqual(math.ceil(per_arm_n_for_gain(0.5)), 499)
        self.assertEqual(math.ceil(per_arm_n_for_gain(0.9)), 104)

    def test_diff_halfwidth(self):
        # n=100/nhánh, nền 80%: nửa độ rộng ~9,98 điểm > chính gain 8,8
        self.assertAlmostEqual(diff_halfwidth_pp(0.8, 100), 9.98, delta=0.05)
        self.assertGreater(diff_halfwidth_pp(0.8, 100), 8.8)
        self.assertAlmostEqual(diff_halfwidth_pp(0.8, 500), 4.46, delta=0.05)

    def test_worst_task_floor_mean(self):
        self.assertEqual(worst_task_floor_mean(), Fraction(366, 5))  # 73,2

    def test_worst_task_equal_trials(self):
        # 56/60, 15/task: dồn 4 thất bại vào một task -> 11/15 = 73,3%
        self.assertEqual(worst_task_equal_trials(56, 15), Fraction(11, 15))

    def test_failure_cut_monotone_in_base(self):
        cuts = [gain_readings(b)["failure_cut_pct"] for b in (30, 50, 70, 80, 90)]
        self.assertEqual(cuts, sorted(cuts))


if __name__ == "__main__":
    unittest.main()
