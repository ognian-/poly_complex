"""Work 1799: support and trivial valuation do not recover chirotopes."""
from __future__ import annotations

import argparse
from itertools import combinations

from reflected_matrix_tropical_common import emit_artifact
from sign_krasner_hyperfield_ladder import sadd_sets

IDENTIFIER = "Coh_poly/work1799-matroid-coefficient-shadow-separation/v1"
ARCHIVE_PATH = "evidence/matroid-coefficient-shadow-separation-v1.json"


def det2(a, b): return a[0] * b[1] - a[1] * b[0]
def sign(x): return 0 if x == 0 else (1 if x > 0 else -1)


def packet(columns):
    minors = tuple(det2(columns[i], columns[j]) for i, j in combinations(range(4), 2))
    signs = tuple(sign(x) for x in minors)
    support = tuple(int(x != 0) for x in minors)
    trivial_valuation = tuple(0 if x else None for x in minors)
    terms = (minors[0] * minors[5], -minors[1] * minors[4], minors[2] * minors[3])
    sign_sum = frozenset({0})
    for term in map(sign, terms):
        sign_sum = sadd_sets(sign_sum, frozenset({term}))
    return {"columns": columns, "minors_12_13_14_23_24_34": minors,
            "chirotope": signs, "Krasner_support": support,
            "trivial_valuation": trivial_valuation,
            "Pluecker_terms": terms, "sign_Pluecker_zero": 0 in sign_sum}


def build(write=False):
    first = packet(((1, 0), (0, 1), (1, 1), (1, 2)))
    second = packet(((1, 0), (0, 1), (1, 1), (2, 1)))
    checks = {
        "both_realize_uniform_U24": first["Krasner_support"] == second["Krasner_support"] == (1,) * 6,
        "trivial_valuations_agree": first["trivial_valuation"] == second["trivial_valuation"] == (0,) * 6,
        "labelled_chirotopes_differ": first["chirotope"] != second["chirotope"],
        "difference_is_not_global_sign": first["chirotope"] != tuple(-x for x in second["chirotope"]),
        "first_exact_Pluecker_relation": sum(first["Pluecker_terms"]) == 0,
        "second_exact_Pluecker_relation": sum(second["Pluecker_terms"]) == 0,
        "first_sign_relation": first["sign_Pluecker_zero"],
        "second_sign_relation": second["sign_Pluecker_zero"],
        "support_forgetting_is_strict": first["Krasner_support"] == second["Krasner_support"] and first["chirotope"] != second["chirotope"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "two labelled real U(2,4) realizations have equal Krasner and trivial-tropical shadows but distinct sign chirotopes",
        "models": (first, second),
        "strict_ladder": "real Pluecker coordinates -> sign chirotope -> Krasner support",
        "orthogonal_control": "trivial valuation records no additional distinction in this pair",
        "scope_guards": (
            "labelled chirotopes are compared; no non-isomorphism claim is made after arbitrary relabelling/reorientation",
            "support satisfying a hyperfield circuit relation does not imply realizability over a prescribed source field",
            "weak and strong matroids over general hyperfields/tracts remain distinct notions",
            "tract, hypersystem, and hyperfield coefficient semantics are not identified",
        ),
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
