from itertools import product
from random import Random
import unittest

from skip_cover import shortest


def accepts(rows, starts, goals, word):
    for state in starts:
        current = {state}
        for symbol in word:
            current |= {rows[symbol][x] for x in current}
        if not current.intersection(goals):
            return False
    return True


class TestOffer(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(shortest([[]], [], [], 0), ())

    def test_no_goal(self):
        self.assertIsNone(shortest([[0]], [0], [], 100))

    def test_direction(self):
        self.assertEqual(shortest([[1, 1, 2], [0, 2, 2]], [0], [2], 2), (0, 1))

    def test_skip(self):
        self.assertEqual(shortest([[1, 0]], [0, 1], [0], 1), (0,))

    def test_invalid(self):
        for a, b, c, d in [([], [], [], 0), ([[0], []], [], [], 0),
                            ([[1]], [], [], 0), ([[0]], [-1], [], 0),
                            ([[0]], [], [0], -1)]:
            with self.assertRaises(ValueError):
                shortest(a, b, c, d)

    def test_forward(self):
        rng = Random(123)
        for _ in range(800):
            n = rng.randint(1, 7)
            rows = [[rng.randrange(n) for _ in range(n)] for _ in range(3)]
            starts = [i for i in range(n) if rng.randrange(2)]
            goals = [i for i in range(n) if rng.randrange(2)]
            depth = rng.randrange(6)
            result = shortest(rows, starts, goals, depth)
            options = (w for h in range(depth + 1) for w in product(range(3), repeat=h))
            ref = next((w for w in options if accepts(rows, starts, goals, w)), None)
            if ref is None:
                self.assertIsNone(result)
            else:
                self.assertTrue(accepts(rows, starts, goals, result))
                self.assertEqual(len(result), len(ref))
