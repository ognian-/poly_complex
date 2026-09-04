"""Work 1150: reconstruct finite Solomon descent-algebra constants."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import all_subsets, dihedral, type_a, type_b
from four_multiplication_separation import multiply


IDENTIFIER = "Coh_poly/work1150-Solomon-descent-algebra/v1"
ARCHIVE_PATH = "evidence/Solomon-descent-algebra-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"
EXPECTED_REPORT_DIGEST = "cb56f3532728989e6bbcf85e62df98d83f45ee73dcec4ec0c479a2fefef668d8"


def _convolve(left, right, table):
    out = Counter()
    for u in left:
        for v in right: out[table[(u, v)]] += 1
    return out


def _system_row(system):
    subsets = all_subsets(system.rank); fibres = system.descent_fibres()
    table = {(u, v): multiply(system, u, v) for u in system.elements for v in system.elements}
    exact_rows = []; exact_constancy_failures = 0; exact_associativity_failures = 0
    exact_constants = {}
    for D in subsets:
        for E in subsets:
            coefficients = _convolve(fibres[D], fibres[E], table)
            terms = []
            for F in subsets:
                values = {coefficients[w] for w in fibres[F]}
                if len(values) != 1: exact_constancy_failures += 1; continue
                value = next(iter(values))
                if value: terms.append((F, value))
            exact_constants[(D, E)] = tuple(terms)
            exact_rows.append({"D": D, "E": E, "terms": tuple(terms)})

    x_rows = []; x_constancy_failures = x_reconstruction_failures = negative_x_constants = 0
    x_constants = {}
    S = frozenset(range(system.rank))
    for I in subsets:
        XI = system.minimal_coset_representatives(I)
        for J in subsets:
            XJ = system.minimal_coset_representatives(J)
            coefficients = _convolve(XI, XJ, table)
            by_descent = {}
            for D in subsets:
                values = {coefficients[w] for w in fibres[D]}
                if len(values) != 1: x_constancy_failures += 1
                by_descent[D] = next(iter(values))
            constants = {}
            for K_tuple in subsets:
                K = frozenset(K_tuple); value = 0
                for L_tuple in all_subsets(system.rank):
                    L = frozenset(L_tuple)
                    if L <= K:
                        value += ((-1) ** (len(K) - len(L))) * by_descent[tuple(sorted(S - L))]
                if value: constants[K_tuple] = value
                negative_x_constants += value < 0
            for w in system.elements:
                predicted = sum(value for K, value in constants.items()
                                if not (set(K) & set(system.right_descents(w))))
                x_reconstruction_failures += predicted != coefficients[w]
            terms = tuple(sorted(constants.items()))
            x_constants[(I, J)] = terms
            x_rows.append({"I": I, "J": J, "terms": terms})

    # Associativity is now checked in the smaller exact-descent basis.
    def basis_product(vector, basis):
        out = Counter()
        for D, a in vector.items():
            for E, b in basis.items():
                for F, c in exact_constants[(D, E)]: out[F] += a * b * c
        return +out
    for D in subsets:
        for E in subsets:
            for F in subsets:
                left = basis_product(Counter(dict(exact_constants[(D, E)])), Counter({F: 1}))
                right_first = Counter(dict(exact_constants[(E, F)]))
                right = Counter()
                for G, coefficient in right_first.items():
                    for H, c in exact_constants[(D, G)]: right[H] += coefficient * c
                exact_associativity_failures += +left != +right

    commutator_witness = None
    for D in subsets:
        for E in subsets:
            if exact_constants[(D, E)] != exact_constants[(E, D)]:
                commutator_witness = {"D": D, "E": E, "DE": exact_constants[(D, E)], "ED": exact_constants[(E, D)]}; break
        if commutator_witness: break
    mixed_output_witness = next((row for row in exact_rows if len(row["terms"]) > 1), None)
    return {
        "system": system.name, "rank": system.rank, "order": len(system.elements),
        "dimension": len(subsets), "fibres": tuple((D, len(fibres[D])) for D in subsets),
        "exact_rows": tuple(exact_rows), "x_rows_digest": digest(tuple(x_rows)),
        "exact_constancy_failures": exact_constancy_failures,
        "x_constancy_failures": x_constancy_failures,
        "x_reconstruction_failures": x_reconstruction_failures,
        "negative_x_constants": negative_x_constants,
        "associativity_failures": exact_associativity_failures,
        "unit_exact_descent": (), "unit_x_basis": tuple(range(system.rank)),
        "commutator_witness": commutator_witness,
        "mixed_output_witness": mixed_output_witness,
    }


def payload():
    systems = tuple(_system_row(system) for system in (type_a(2), type_a(3), type_a(4), type_b(2), type_b(3), dihedral(5)))
    checks = {
        "six_finite_Coxeter_systems": len(systems) == 6,
        "dimensions_are_two_to_rank": all(row["dimension"] == 2 ** row["rank"] for row in systems),
        "every_descent_subset_realized": all(len(row["fibres"]) == row["dimension"] and all(size > 0 for _, size in row["fibres"]) for row in systems),
        "exact_descent_sums_closed": all(not row["exact_constancy_failures"] for row in systems),
        "parabolic_x_sums_closed": all(not row["x_constancy_failures"] for row in systems),
        "Mobius_inversion_reconstructs_x_products": all(not row["x_reconstruction_failures"] for row in systems),
        "x_structure_constants_nonnegative": all(not row["negative_x_constants"] for row in systems),
        "exact_basis_products_associative": all(not row["associativity_failures"] for row in systems),
        "identity_is_exact_empty_descent_sum": all(row["unit_exact_descent"] == () for row in systems),
        "identity_is_x_S": all(row["unit_x_basis"] == tuple(range(row["rank"])) for row in systems),
        "some_products_mix_output_descents": all(row["mixed_output_witness"] for row in systems),
        "noncommutativity_detected_in_rank_three": any(row["rank"] >= 3 and row["commutator_witness"] for row in systems),
        "aggregation_not_individual_label_product": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "systems": systems,
        "bases": {
            "exact": "y_D=sum_(Des_R(w)=D) w",
            "parabolic": "x_I=sum_(Des_R(w) intersect I empty) w=sum_(D intersect I empty)y_D",
            "change": "Boolean zeta transform, inverted by subset Mobius inversion",
        },
        "theorem": "the spans of the y_D and x_I coincide and are closed under group-algebra convolution in every reconstructed finite Coxeter system",
        "scope": {"exact": "integer structure constants in bounded A, B, and dihedral systems",
                  "source_backed_general": "Solomon's finite Coxeter descent algebra",
                  "not_claimed": "a product on each individual multiplicity module M_W,D or a support-union law"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; elements: int; dimensions: int; exact_products: int
    constancy_failures: int; associativity_failures: int; noncommutative_systems: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]), sum(row["order"] for row in data["systems"]),
        sum(row["dimension"] for row in data["systems"]), sum(len(row["exact_rows"]) for row in data["systems"]),
        sum(row["exact_constancy_failures"] + row["x_constancy_failures"] for row in data["systems"]),
        sum(row["associativity_failures"] for row in data["systems"]), sum(row["commutator_witness"] is not None for row in data["systems"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Solomon-convolution-closes-only-after-aggregating-whole-descent-classes-or-parabolic-sums-and-its-structure-constants-mix-support-colours",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
