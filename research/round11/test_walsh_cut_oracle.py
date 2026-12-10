"""Exact small-set controls for the Walsh direction-demand oracle."""
import itertools
import random
import unittest
from walsh_cut_oracle import walsh_cut
from verify_walsh_eight import DIRECTIONS


def pairs(A, D):
    S = set(A)
    return {d: sum((x ^ d) in S for x in S) // 2 for d in D}


class WalshOracleTests(unittest.TestCase):
    def test_four_endgames(self):
        for D in DIRECTIONS:
            with self.subTest(D=D):
                c = walsh_cut(5, 8, D, {d: 2 for d in D})
                self.assertTrue(c.excluded)
                self.assertEqual(c.maximum_total_pairs, 15)
                self.assertEqual(c.required_cross_pairs, 4)
                self.assertEqual(c.minimum_minority_size, 1)

    def test_complete_small_fibres_across_random_fixed_D(self):
        rng = random.Random(157)
        for _ in range(17):
            D = tuple(sorted(rng.sample(range(1,16), rng.randint(2,11))))
            for a in (1,2,3,4):
                for A in itertools.combinations(range(16),a):
                    req = pairs(A,D)
                    c = walsh_cut(4,a,D,req)
                    self.assertFalse(c.excluded)
                    self.assertGreaterEqual(c.maximum_total_pairs, sum(req.values()))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            walsh_cut(5,8,(2,2),{2:2})
        with self.assertRaises(ValueError):
            walsh_cut(5,8,(3,4),{9:1})
        with self.assertRaises(ValueError):
            walsh_cut(5,8,(3,4),{3:-1})


if __name__ == "__main__":
    unittest.main()
