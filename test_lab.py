import math
from lab import sigmoid
import unittest
from lab import lab01


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter01(unittest.TestCase):
    def test_experiment(self):
        r = lab01(None)
        same(r['yes'], [sigmoid(2), sigmoid(-2.5), sigmoid(1)])


if __name__ == "__main__":
    unittest.main()
