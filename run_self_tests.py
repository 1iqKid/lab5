"""Небольшой запуск проверок без установки pytest."""
import unittest
from num_series import (
    mean, median, spread, simple_moving_average,
    centered_moving_average, exponential_moving_average,
    random_series, sine_series, trend_series,
)


class SeriesTests(unittest.TestCase):
    def test_stats(self):
        self.assertEqual(mean([1, 2, 3]), 2)
        self.assertEqual(median([1, 2, 3, 4]), 2.5)
        self.assertEqual(spread([1, 2, 3]), 2)

    def test_moving_average(self):
        self.assertEqual(simple_moving_average([1, 2, 3, 4, 5], 3), [2, 3, 4])
        self.assertEqual(centered_moving_average([1, 2, 3, 4, 5], 3), [2, 3, 4])
        self.assertEqual(exponential_moving_average([1, 2, 3], 0.5), [1, 1.5, 2.25])

    def test_generators(self):
        self.assertEqual(len(random_series(5, seed=1)), 5)
        self.assertEqual(len(sine_series(5)), 5)
        self.assertEqual(len(trend_series(5)), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
