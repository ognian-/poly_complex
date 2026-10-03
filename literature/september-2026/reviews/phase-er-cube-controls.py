"""Exact finite observer controls; no lopsided classification theorem proof."""
from itertools import combinations
from math import comb
import json


def cubical_counts(vertices, dimension):
    counts = []
    allbits = (1 << dimension) - 1
    for degree in range(dimension + 1):
        total = 0
        for varying in combinations(range(dimension), degree):
            mask = sum(1 << i for i in varying)
            for fixed in range(1 << dimension):
                if fixed & mask:
                    continue
                face = {fixed | x for x in range(1 << dimension)
                        if x & (allbits ^ mask) == 0}
                if face <= vertices:
                    total += 1
        counts.append(total)
    return counts


def support_transform(vertices, dimension):
    return [sum(comb(v.bit_count(), degree)
                for v in vertices if v.bit_count() >= degree)
            for degree in range(dimension + 1)]


def run():
    punctured = set(range(1, 15))
    punctured_profile = cubical_counts(punctured, 4)
    assert punctured_profile == [14, 24, 12, 0, 0]
    # The source's graph is a one-vertex amalgam, not graph join.
    # A cube of dimension >=2 cannot cross that cut vertex.
    cycle_profile = [6, 6, 0, 0, 0]
    amalgam_profile = [a+b for a, b in zip(punctured_profile, cycle_profile)]
    amalgam_profile[0] -= 1
    assert amalgam_profile == [19, 30, 12, 0, 0]
    excluded_pairs = {(0, 1), (2, 3), (4, 5)}
    daisy = {0} | {1 << i for i in range(6)}
    daisy |= {sum(1 << i for i in p) for p in combinations(range(6), 2)
              if p not in excluded_pairs}
    daisy_profile = cubical_counts(daisy, 6)
    assert daisy_profile == [19, 30, 12, 0, 0, 0, 0]
    assert daisy_profile == support_transform(daisy, 6)
    assert sum((-1)**i * x for i, x in enumerate(amalgam_profile)) == 1
    assert sum((-1)**i * x for i, x in enumerate(cycle_profile)) == 0
    # Exhaust every nonempty downset in the labelled three-dimensional cube.
    checks = 0
    for selection in range(1, 1 << 8):
        vertices = {v for v in range(8) if selection & (1 << v)}
        downset = all(w in vertices for v in vertices for w in range(8)
                      if w & v == w)
        if not downset:
            continue
        counts = cubical_counts(vertices, 3)
        assert counts == support_transform(vertices, 3)
        assert sum((-1)**i*x for i, x in enumerate(counts)) == 1
        checks += 1
    assert checks == 19
    return {"schema": "SeptemberFiniteObserverControl-v1", "phase": "PhaseER",
            "punctured_Q4_profile": punctured_profile,
            "C6_profile": cycle_profile,
            "one_vertex_amalgam_profile": amalgam_profile,
            "daisy_profile": daisy_profile,
            "nonempty_Q3_downsets_checked": checks,
            "global_alternating_count": 1,
            "local_C6_alternating_count": 0,
            "scope": "Exact finite counts and binomial transforms, not a proof of the imported lopsided graph classification or an executable atlas fold.",
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
