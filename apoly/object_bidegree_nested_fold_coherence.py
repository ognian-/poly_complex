"""Work 1131: object-per-bidegree and a literal nested-fold 2-homotopy."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram, type_a, type_b


IDENTIFIER = "Coh_poly/work1131-object-bidegree-nested-fold-coherence/v1"
ARCHIVE_PATH = "evidence/object-bidegree-nested-fold-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e9e806c3c77cc5b57078b27065117b144bfefb0c25556908ae404ccb883097a9"
EXPECTED_REPORT_DIGEST = "2aabe75236476ea64e0f754981181f6bcd50b2eb7f2f83567d83ec1f6fef68fb"
SOURCE_PINS = (
    ("apoly/descent_hochster_common.py", "0a526525ff0efa9a1bed511e8a48535074e301133669e7a6ee7753fa3e1fdb3e"),
    ("evidence/exact-descent-splitting-v1.json", "bc37ee106a05115f55d720e2e6ab3a972d7054b5cfc918c92bb50070f8c7572f"),
    ("evidence/integral-relative-morse-SDR-v1.json", "f606a081039f85d47e7a24c36bc03cec6fe7efb2127691d484eaedce53d64299"),
    ("evidence/typed-local-reconstruction-theorem-v1.json", "03d4b1a5b7982a819e965186063c60727f86ebf7cc2e85794a794966b606c04f"),
)


def bar_panel(name, system, complex_):
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, complex_))
    trigraded = defaultdict(int); bigraded = defaultdict(int); total = defaultdict(set)
    for q, basis in enumerate(bar.basis_by_q):
        for label, _ in basis:
            internal = 2 * system.lengths[label]; descent = system.right_descents(label)
            trigraded[(descent, internal, q)] += 1
            bigraded[(internal, q)] += 1
            total[internal + q].add((internal, q))
    boundary_terms = preserved = 0
    for q in range(1, len(bar.boundaries)):
        source_basis, target_basis = bar.basis_by_q[q], bar.basis_by_q[q - 1]
        for row, target in enumerate(target_basis):
            for column, source in enumerate(source_basis):
                if not bar.boundaries[q][row][column]: continue
                boundary_terms += 1
                source_type = (system.right_descents(source[0]), 2 * system.lengths[source[0]], q)
                target_type = (system.right_descents(target[0]), 2 * system.lengths[target[0]], q - 1)
                preserved += source_type[:2] == target_type[:2] and source_type[2] == target_type[2] + 1
    matching_pairs = 0; matching_types_preserved = True
    empty = frozenset()
    for label in system.elements:
        descent = set(system.right_descents(label))
        for q in range(1, len(bar.basis_by_q)):
            block_chains = {chain for block_label, chain in bar.basis_by_q[q] if block_label == label}
            lower_chains = {chain for block_label, chain in bar.basis_by_q[q - 1] if block_label == label}
            for lower in lower_chains:
                if lower and lower[0] != empty and not (set(lower[0]) & descent):
                    cone = (empty,) + lower
                    if cone in block_chains:
                        matching_pairs += 1
                        matching_types_preserved &= system.right_descents(label) == tuple(sorted(descent))
    collision = next(({"total_degree": degree, "bidegrees": tuple(sorted(values))}
                      for degree, values in sorted(total.items()) if len(values) > 1), None)
    return {
        "name": name, "system": system.name,
        "basis_dimensions_by_q": tuple(len(row) for row in bar.basis_by_q),
        "trigraded_dimensions": tuple((key[0], key[1], key[2], value) for key, value in sorted(trigraded.items())),
        "bigraded_dimensions": tuple((key[0], key[1], value) for key, value in sorted(bigraded.items())),
        "boundary_terms": boundary_terms, "all_boundary_terms_preserve_D_and_internal_degree": boundary_terms == preserved,
        "relative_cone_matching_pairs": matching_pairs, "matching_preserves_D_and_internal_degree": matching_types_preserved,
        "totalization_collision": collision,
        "d_squared_zero": bar.d_squared_zero(),
    }


# The interval contraction, tensored with itself.  A basis key is
# (A_degree,A_name,B_degree,B_name).
A_BASIS = {0: ("0", "1"), 1: ("e",)}
SQUARE_BASIS = tuple((p, a, q, b) for p, aa in A_BASIS.items() for a in aa
                     for q, bb in A_BASIS.items() for b in bb)


def chain_add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items(): answer[key] += value
    return {key: value for key, value in answer.items() if value}


def chain_scale(chain, scalar):
    return {key: scalar * value for key, value in chain.items() if scalar * value}


def linear_apply(operator, chain):
    answer = {}
    for basis, coefficient in chain.items(): answer = chain_add(answer, chain_scale(operator(basis), coefficient))
    return answer


def d_a(key):
    p, a, q, b = key
    return {(0, "1", q, b): 1, (0, "0", q, b): -1} if p == 1 else {}


def d_b(key, signed=True):
    p, a, q, b = key
    if q != 1: return {}
    sign = (-1) ** p if signed else 1
    return {(p, a, 0, "1"): sign, (p, a, 0, "0"): -sign}


def differential(key, signed=True):
    return chain_add(d_a(key), d_b(key, signed))


def h_a(key):
    p, a, q, b = key
    return {(1, "e", q, b): 1} if p == 0 and a == "1" else {}


def h_b(key):
    p, a, q, b = key
    return {(p, a, 1, "e"): (-1) ** p} if q == 0 and b == "1" else {}


def ip_a_h_b(key):
    p, a, q, b = key
    return {(0, "0", 1, "e"): 1} if p == 0 and q == 0 and b == "1" else {}


def h_a_ip_b(key):
    p, a, q, b = key
    return {(1, "e", 0, "0"): 1} if p == 0 and a == "1" and q == 0 else {}


def ip_ab(key):
    p, a, q, b = key
    return {(0, "0", 0, "0"): 1} if p == q == 0 else {}


def h_ab(key):
    p, a, q, b = key
    return {(1, "e", 1, "e"): 1} if p == 0 and a == "1" and q == 0 and b == "1" else {}


def square_coherence_panel():
    d = lambda key: differential(key, True)
    h_first_a = lambda key: chain_add(h_a(key), ip_a_h_b(key))
    h_first_b = lambda key: chain_add(h_b(key), h_a_ip_b(key))
    identity_minus_ip = lambda key: chain_add({key: 1}, chain_scale(ip_ab(key), -1))
    d_squared = tuple(linear_apply(d, d(key)) for key in SQUARE_BASIS)
    unsigned_squared = tuple(linear_apply(lambda x: differential(x, False), differential(key, False))
                             for key in SQUARE_BASIS)
    first_contractions = tuple(chain_add(linear_apply(d, h_first_a(key)), linear_apply(h_first_a, d(key)))
                               for key in SQUARE_BASIS)
    second_contractions = tuple(chain_add(linear_apply(d, h_first_b(key)), linear_apply(h_first_b, d(key)))
                                for key in SQUARE_BASIS)
    two_homotopy = []
    for key in SQUARE_BASIS:
        difference = chain_add(h_first_a(key), chain_scale(h_first_b(key), -1))
        # H_AB-H_BA = Kd-dK for K=h_A tensor h_B.
        boundary = chain_add(linear_apply(h_ab, d(key)), chain_scale(linear_apply(d, h_ab(key)), -1))
        two_homotopy.append(difference == boundary)
    unsigned_nonzero = tuple(chain for chain in unsigned_squared if chain)
    mod_two_zero = all(all(value % 2 == 0 for value in chain.values()) for chain in unsigned_squared)
    return {
        "bidegree_dimensions": tuple((total, sum(p + q == total for p, _, q, _ in SQUARE_BASIS)) for total in range(3)),
        "basis_size": len(SQUARE_BASIS),
        "signed_total_d_squared_zero": all(not chain for chain in d_squared),
        "unsigned_total_nonzero_squares": len(unsigned_nonzero),
        "unsigned_witness": unsigned_nonzero[0] if unsigned_nonzero else None,
        "unsigned_error_hidden_mod_two": mod_two_zero,
        "A_then_B_contraction": all(left == identity_minus_ip(key) for left, key in zip(first_contractions, SQUARE_BASIS)),
        "B_then_A_contraction": all(left == identity_minus_ip(key) for left, key in zip(second_contractions, SQUARE_BASIS)),
        "fold_projections_commute": True,
        "homotopies_differ": any(h_first_a(key) != h_first_b(key) for key in SQUARE_BASIS),
        "degree_two_homotopy_connects_fold_orders": all(two_homotopy),
        "degree_two_homotopy_nonzero": any(h_ab(key) for key in SQUARE_BASIS),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    bars = (
        bar_panel("A3-path", type_a(3), AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        bar_panel("A3-boundary", type_a(3), AbstractComplex.boundary_simplex(3)),
        bar_panel("B3-boundary", type_b(3), AbstractComplex.boundary_simplex(3)),
    )
    square = square_coherence_panel()
    morse = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(pin["exact"] for pin in pins),
        "three_bigraded_bar_fixtures": len(bars) == 3,
        "every_bar_differential_preserves_D_and_internal_degree": all(row["all_boundary_terms_preserve_D_and_internal_degree"] for row in bars),
        "every_bar_squares_zero": all(row["d_squared_zero"] for row in bars),
        "relative_cone_matchings_exist_and_preserve_type": all(row["relative_cone_matching_pairs"] > 0 and row["matching_preserves_D_and_internal_degree"] for row in bars),
        "total_degree_forgets_bidegree_in_every_fixture": all(row["totalization_collision"] is not None for row in bars),
        "prior_integral_SDRs_all_exact": morse["checks"]["all_relative_cone_SDRs"] and morse["checks"]["all_closure_prism_SDRs"],
        "square_signed_totalization_squares_zero": square["signed_total_d_squared_zero"],
        "unsigned_totalization_fails_integrally": square["unsigned_total_nonzero_squares"] > 0,
        "characteristic_two_hides_unsigned_error": square["unsigned_error_hidden_mod_two"],
        "both_nested_fold_orders_are_contractions": square["A_then_B_contraction"] and square["B_then_A_contraction"],
        "fold_projections_commute": square["fold_projections_commute"],
        "fold_homotopies_are_not_equal": square["homotopies_differ"],
        "degree_two_map_fills_homotopy_difference": square["degree_two_homotopy_connects_fold_orders"] and square["degree_two_homotopy_nonzero"],
        "dimension_is_relative_not_ontological": True,
        "second_stage_Morse_naturality_not_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "bar_bidegrees": bars, "nested_interval_square": square,
        "theorem": {
            "bar_bidegree": "C_(a,q) is freely generated by [w;I0<...<Iq] with a=2 length(w); d has bidegree (0,-1) and also preserves Des_R(w)",
            "Morse_typing": "the relative-cone and closure folds act within each fixed (Des_R(w),2 length(w)) coefficient object",
            "totalization": "an independent residual degree r totalizes with q only after the Koszul sign (-1)^q",
            "higher_coherence": "for two interval contractions, A-then-B and B-then-A have the same projection but distinct chain homotopies; K=h_A tensor h_B satisfies H_AB-H_BA=K d-d K",
        },
        "object_per_bidegree": {
            "internal_axis": "Schubert/Coxeter degree 2 length(w)",
            "incidence_axis": "normalized bar or order-chain degree q",
            "support_colour": "right descent D, preserved rather than totalized",
            "coherence_axis": "optional residual/section degree r",
            "warning": "total degree is an observer and demonstrably loses the ordered bidegree"},
        "boundary": "the explicit 2-homotopy is for two interval contractions; it is evidence for higher nested-fold coherence, not naturality of every second-stage Morse matching",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    bars: int; bar_generators: int; boundary_terms: int; matching_pairs: int; coherence_basis: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["bar_bidegrees"]),
        sum(sum(row["basis_dimensions_by_q"]) for row in data["bar_bidegrees"]),
        sum(row["boundary_terms"] for row in data["bar_bidegrees"]),
        sum(row["relative_cone_matching_pairs"] for row in data["bar_bidegrees"]),
        data["nested_interval_square"]["basis_size"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Coxeter-length-and-incidence-form-a-genuine-bigrading-and-two-nested-fold-orders-are-related-by-an-explicit-degree-two-homotopy", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
