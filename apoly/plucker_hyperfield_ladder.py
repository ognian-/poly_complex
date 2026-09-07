"""Work 1797: one Pluecker circuit across exact, sign, Krasner, tropical layers."""
from __future__ import annotations

import argparse
from itertools import combinations

from reflected_matrix_tropical_common import emit_artifact
from sign_krasner_hyperfield_ladder import sadd_sets, smul

IDENTIFIER = "Coh_poly/work1797-Pluecker-hyperfield-ladder/v1"
ARCHIVE_PATH = "evidence/Pluecker-hyperfield-ladder-v1.json"


def det2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sign(value):
    return 0 if value == 0 else (1 if value > 0 else -1)


def v2(value):
    if value == 0: return None
    value = abs(value); answer = 0
    while value % 2 == 0:
        value //= 2; answer += 1
    return answer


def sign_hypersum(values):
    answer = frozenset({0})
    for value in values:
        answer = sadd_sets(answer, frozenset({value}))
    return answer


def krasner_add(a, b):
    if not a: return frozenset({b})
    if not b: return frozenset({a})
    return frozenset({0, 1})


def krasner_hypersum(values):
    answer = frozenset({0})
    for value in values:
        answer = frozenset(z for a in answer for z in krasner_add(a, value))
    return answer


def build(write=False):
    columns = ((1, 0), (0, 1), (1, 1), (1, 2))
    minors = {(i + 1, j + 1): det2(columns[i], columns[j])
              for i, j in combinations(range(4), 2)}
    terms = (
        minors[(1, 2)] * minors[(3, 4)],
        -minors[(1, 3)] * minors[(2, 4)],
        minors[(1, 4)] * minors[(2, 3)],
    )
    signs = tuple(sign(x) for x in terms)
    supports = tuple(int(x != 0) for x in terms)
    valuations = tuple(v2(x) for x in terms)
    minimum = min(x for x in valuations if x is not None)
    checks = {
        "six_nonzero_minors": len(minors) == 6 and all(minors.values()),
        "minor_packet_exact": tuple(minors.values()) == (1, 1, 2, -1, -1, 1),
        "exact_Pluecker_sum_zero": sum(terms) == 0 and terms == (1, 1, -2),
        "sign_hyperrelation_contains_zero": 0 in sign_hypersum(signs),
        "Krasner_hyperrelation_contains_zero": 0 in krasner_hypersum(supports),
        "tropical_minimum_attained_twice": sum(x == minimum for x in valuations) >= 2,
        "tropical_packet_is_0_0_1": valuations == (0, 0, 1),
        "every_shadow_is_forward_sound": all((sum(terms) == 0,
                                                0 in sign_hypersum(signs),
                                                0 in krasner_hypersum(supports))),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the U(2,4) Pluecker circuit maps soundly from exact minors to sign and Krasner hyperrelations and to the tropical minimum-twice relation",
        "columns": columns,
        "minors": tuple((ij, value) for ij, value in minors.items()),
        "Pluecker_terms": terms,
        "sign_terms": signs,
        "Krasner_support_terms": supports,
        "v2_terms": valuations,
        "information_order": ("exact_minor", "sign_chirotope", "support_matroid"),
        "orthogonal_valuation_leg": "v2 is not ordered below sign; the pair forms an enriched coefficient packet",
        "boundary": "zero membership in a shadow is necessary for this realization, not a converse realizability theorem",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
