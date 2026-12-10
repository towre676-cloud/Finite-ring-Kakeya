"""Check sharpness and classify equality configurations for the Walsh endgame.

Four 8-direction Cayley graphs on F2^5; the analytic theorem restricts
extremizers to the two chi-star halfspaces, leaving 2*C(16,8) tests.
"""
from itertools import combinations
from verify_walsh_eight import DIRECTIONS, sign as dot_sign


def classify():
    results = []
    for k, D in enumerate(DIRECTIONS, 1):
        lambdas = [sum(dot_sign(chi, d) for d in D) for chi in range(32)]
        special = [chi for chi in range(1, 32) if lambdas[chi] == 4]
        assert len(special) == 1
        special = special[0]
        all_maximizers = []
        for sign in (-1, 1):
            half = [x for x in range(32) if dot_sign(special, x) == sign]
            assert len(half) == 16
            maximum = 0
            equalities = 0
            for subset in combinations(half, 8):
                A = set(subset)
                E = sum((x ^ d) in A for x in A for d in D) // 2
                maximum = max(maximum, E)
                if E != 16:
                    continue
                equalities += 1
                base = subset[0]
                S = {x ^ base for x in subset}
                assert len(S) == 8 and 0 in S
                assert all(x ^ y in S for x in S for y in S)
                assert sum(sum((x ^ d) in A for x in A) // 2 >= 2
                           for d in D) <= 6
                all_maximizers.append(subset)
            assert maximum == 16 and equalities == 6
        assert len(all_maximizers) == 12
        results.append(dict(direction_set=k, maximum_edges=16,
                            equality_count=12,
                            equality_cases_all_affine_three_spaces=True,
                            candidates_checked=25740,
                            example=list(all_maximizers[0])))
    return results


if __name__ == "__main__":
    import json
    print(json.dumps(classify(), indent=2))
