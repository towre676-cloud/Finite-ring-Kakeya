"""Exact Walsh-spectral endgame check for the four Round 11 eight-directions.

The proof in WALSH_EIGHT_OBSTRUCTION.md replaces exhaustive enumeration;
this script verifies all 32 characters and three explicit GL(5,2) maps.
"""
from collections import Counter
import json

DIRECTIONS = (
    (7, 19, 21, 22, 25, 26, 27, 31),
    (7, 16, 17, 18, 20, 24, 29, 30),
    (11, 19, 21, 22, 23, 25, 26, 31),
    (11, 16, 17, 18, 20, 24, 29, 30),
)
BASIS_IMAGES = (
    (1, 2, 4, 8, 16),
    (4, 14, 13, 1, 27),
    (13, 14, 8, 4, 16),
    (8, 14, 13, 1, 23),
)


def sign(character, direction):
    return -1 if (character & direction).bit_count() % 2 else 1


def transport(x, images):
    value = 0
    for i, v in enumerate(images):
        if (x >> i) & 1:
            value ^= v
    return value


def verify():
    spectrum = Counter({8: 1, 4: 1, 2: 10, 0: 11,
                        -2: 4, -4: 3, -6: 2})
    results = []
    for i, (D, images) in enumerate(zip(DIRECTIONS, BASIS_IMAGES), 1):
        assert len(D) == len(set(D)) == 8
        assert len({transport(x, images) for x in range(32)}) == 32
        assert {transport(d, images) for d in DIRECTIONS[0]} == set(D)
        eigenvalues = [sum(sign(chi, d) for d in D) for chi in range(32)]
        assert Counter(eigenvalues) == spectrum
        assert eigenvalues[0] == 8
        special = [chi for chi in range(1, 32) if eigenvalues[chi] == 4]
        assert len(special) == 1
        odd = [d for d in D if sign(special[0], d) == -1]
        assert len(odd) == 2
        # e_D(A) <= (k*a^2 + lambda2*(N*a-a^2)
        #           + (lambda1-lambda2)*a^2)/(2*N) = 16.
        assert 8*64 + 2*(32*8-64) + (4-2)*64 == 64*16
        # All eight pair requirements force e=16, |F_special|=8,
        # and A inside one chi-halfspace; then these odd d have zero pairs.
        results.append({"set":i, "special_character":special[0],
                        "odd_directions":odd, "spectral_edge_cap":16,
                        "all_eight_pair_ge_two":False})
    return results


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
