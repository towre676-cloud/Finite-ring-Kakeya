"""Exact XOR-direction pair-demand bound from Walsh characters.

For A subset F2^n, p_A(d) counts unordered pairs of difference d.
Given necessary lower bounds required[d], this module returns a rigorously
valid upper bound for total D pairs, with a uniqueness/parity refinement.
Only integer arithmetic and 2^n character sums are used.
"""
from dataclasses import dataclass
from typing import Mapping, Sequence


def parity(x: int) -> int:
    return x.bit_count() & 1


@dataclass(frozen=True)
class Cut:
    n: int
    fibre_size: int
    requirements_total: int
    maximum_total_pairs: int
    special_character: int | None
    top_eigenvalue: int
    next_eigenvalue: int | None
    required_cross_pairs: int
    minimum_minority_size: int
    excluded: bool


def walsh_cut(n: int, fibre_size: int,
              directions: Sequence[int], required: Mapping[int, int]) -> Cut:
    N = 1 << n
    D = tuple(sorted(directions))
    a = fibre_size
    if n < 2 or not (0 <= a <= N) or len(D) != len(set(D)):
        raise ValueError("Invalid group dimension, fibre size or directions")
    if any(d <= 0 or d >= N for d in D):
        raise ValueError("Directions must be nonzero F2 vectors")
    if set(required) - set(D) or any(type(v) is not int or v < 0
                                      for v in required.values()):
        raise ValueError("Every requirement must be nonnegative and in D")
    required_sum = sum(required.values())
    eig = [(chi, sum(1 - 2 * parity(chi & d) for d in D))
           for chi in range(1, N)]
    if not eig:
        raise ValueError("No nontrivial characters")
    best = max(v for _, v in eig)
    stars = [chi for chi, v in eig if v == best]
    if len(stars) == 1 and len(eig) > 1:
        star = stars[0]
        second = max(v for chi, v in eig if chi != star)
        cross = sum(required.get(d, 0) for d in D if parity(star & d))
        minority = next((j for j in range(a // 2 + 1)
                         if j * (a-j) >= cross), None)
        if minority is None:
            upper = -1
            minority = a//2 + 1
        else:
            spectrum_numerator = (len(D)*a*a + second*(N*a-a*a)
                                  + (best-second)*(a-2*minority)**2)
            upper = spectrum_numerator // (2*N)
    else:
        star = None
        second = None
        cross = minority = 0
        upper = (len(D)*a*a + best*(N*a-a*a)) // (2*N)
    return Cut(n, a, required_sum, upper, star, best, second,
               cross, minority, required_sum > upper)


if __name__ == "__main__":
    import json
    from dataclasses import asdict
    from verify_walsh_eight import DIRECTIONS
    for D in DIRECTIONS:
        cut = walsh_cut(5, 8, D, {d: 2 for d in D})
        assert cut.maximum_total_pairs == 15
        assert cut.requirements_total == 16 and cut.excluded
        print(json.dumps(asdict(cut), indent=2))
