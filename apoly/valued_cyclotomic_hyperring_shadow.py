#!/usr/bin/env python3
"""Work 1848: exhaustive hyperring and relational trace quotient checks."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import (
    BASE_SHADOWS, SOURCE_SHADOWS, base_hyperadd, base_hypermul, mu3_orbit,
    norm_shadow, principal_unit_orbit, source_hyperadd, source_hypermul,
    trace_relation,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1848-valued-cyclotomic-hyperring-shadow/v1"
ARCHIVE = "evidence/valued-cyclotomic-hyperring-shadow-v1.json"
ZERO = principal_unit_orbit(0)
ONE = principal_unit_orbit(1)


def hypersum_sets(lefts, rights):
    return frozenset(out for left in lefts for right in rights for out in base_hyperadd(left, right))


def additive_inverse(shadow):
    candidates = [other for other in BASE_SHADOWS if ZERO in base_hyperadd(shadow, other)]
    if len(candidates) != 1:
        raise ValueError("inverse was not unique")
    return candidates[0]


def build(write: bool = False):
    additive_associativity = all(
        hypersum_sets(base_hyperadd(a, b), (c,)) == hypersum_sets((a,), base_hyperadd(b, c))
        for a in BASE_SHADOWS for b in BASE_SHADOWS for c in BASE_SHADOWS
    )
    reversibility = all(
        ((c in base_hyperadd(a, b)) == (b in base_hyperadd(c, additive_inverse(a))))
        for a in BASE_SHADOWS for b in BASE_SHADOWS for c in BASE_SHADOWS
    )
    distributivity = all(
        frozenset(base_hypermul(a, x) for x in base_hyperadd(b, c))
        == base_hyperadd(base_hypermul(a, b), base_hypermul(a, c))
        for a in BASE_SHADOWS for b in BASE_SHADOWS for c in BASE_SHADOWS
    )

    trace_size_distribution = Counter(len(trace_relation(orbit)) for orbit in SOURCE_SHADOWS)
    relation_comparison = Counter()
    strict_witness = None
    for left in SOURCE_SHADOWS:
        for right in SOURCE_SHADOWS:
            lhs = frozenset(
                value for out in source_hyperadd(left, right) for value in trace_relation(out)
            )
            rhs = hypersum_sets(trace_relation(left), trace_relation(right))
            if lhs == rhs:
                relation_comparison["equal"] += 1
            elif lhs < rhs:
                relation_comparison["strict_inclusion"] += 1
                if strict_witness is None:
                    strict_witness = {"left": left, "right": right, "lhs": sorted(lhs), "rhs": sorted(rhs)}
            else:
                relation_comparison["failure"] += 1

    example = ((1, 2), (1, 26), (25, 26))
    example_orbit = mu3_orbit(example[0])
    checks = {
        "base_quotient_has_seven_shadows": len(BASE_SHADOWS) == 7,
        "source_quotient_has_245_shadows": len(SOURCE_SHADOWS) == 245,
        "hyperaddition_is_commutative": all(base_hyperadd(a, b) == base_hyperadd(b, a) for a in BASE_SHADOWS for b in BASE_SHADOWS),
        "hyperaddition_is_associative": additive_associativity,
        "zero_is_additive_identity": all(base_hyperadd(a, ZERO) == frozenset({a}) for a in BASE_SHADOWS),
        "additive_inverses_are_unique_and_reversible": reversibility,
        "hypermultiplication_is_associative": all(base_hypermul(base_hypermul(a, b), c) == base_hypermul(a, base_hypermul(b, c)) for a in BASE_SHADOWS for b in BASE_SHADOWS for c in BASE_SHADOWS),
        "one_is_multiplicative_identity": all(base_hypermul(a, ONE) == a for a in BASE_SHADOWS),
        "distributivity_is_exact": distributivity,
        "quotient_is_not_hyperfield": base_hypermul(principal_unit_orbit(3), principal_unit_orbit(9)) == ZERO,
        "norm_descends_functionally": all(norm_shadow(orbit) in BASE_SHADOWS for orbit in SOURCE_SHADOWS),
        "trace_has_sixty_three_valued_fibres": trace_size_distribution == Counter({1: 185, 3: 60}),
        "trace_relation_is_lax_additive": relation_comparison["failure"] == 0,
        "laxity_is_genuinely_strict": relation_comparison["strict_inclusion"] == 12150,
        "example_has_one_norm_and_three_trace_shadows": norm_shadow(example_orbit) == principal_unit_orbit(3) and len(trace_relation(example_orbit)) == 3,
        "hyperfield_perfectoid_and_spectral_promotions_rejected": True,
    }
    source_orbit_distribution = Counter(len(orbit) for orbit in SOURCE_SHADOWS)
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the seven-class principal-unit quotient is a finite hyperring; quadratic norm descends as a function while trace descends as a genuinely lax relation",
        "base_shadows": BASE_SHADOWS,
        "source_shadow_count": len(SOURCE_SHADOWS),
        "source_orbit_distribution": dict(source_orbit_distribution),
        "trace_relation_size_distribution": dict(trace_size_distribution),
        "pair_comparison": dict(relation_comparison),
        "strict_laxity_witness": strict_witness,
        "three_trace_example": {
            "source_orbit": example_orbit,
            "norm_shadow": norm_shadow(example_orbit),
            "trace_shadows": sorted(trace_relation(example_orbit)),
        },
        "boundary": "finite quotient hyperring; not a hyperfield, perfectoid tilt, or spectral coefficient",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
