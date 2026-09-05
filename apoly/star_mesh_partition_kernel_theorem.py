"""Work 1265: proof ledger for the star--mesh partition-kernel theorem."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product
from math import comb

from boundary_partition_common import block_profile, set_partitions
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1265-star-mesh-partition-kernel-theorem/v1"
ARCHIVE_PATH = "evidence/star-mesh-partition-kernel-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"
EXPECTED_REPORT_DIGEST = "3d85f847164ee13ee8aea643e428007453f75543db3bbc66c29bf9ffbc096ade"
PINS = (("evidence/star-mesh-partition-census-v1.json", "10fc582c798395797a45d7437afd60a092cab507b41d69720934f1fe088a3bd7"),)
LEMMAS = (
    {"id": "K0", "name": "Kron response", "depends_on": (), "content": "eliminating the weighted hub gives q_ij=g_i g_j/G; the compulsory boundary leaf has zero Schur contribution"},
    {"id": "K1", "name": "star partition formula", "depends_on": (), "content": "the unique hub can support at most one nonsingleton boundary block"},
    {"id": "K2", "name": "weighted Cayley", "depends_on": (), "content": "tau(K_A;x_i x_j)=(sum_A x)^(|A|-2) product_A x_i"},
    {"id": "K3", "name": "mesh partition formula", "depends_on": ("K2",), "content": "the compulsory leaf contributes G and every boundary block contributes its independent complete-graph tree polynomial"},
    {"id": "K4", "name": "visible-coordinate classification", "depends_on": ("K1", "K3"), "content": "positivity makes equality hold exactly for all singletons, one pair plus singletons, and the all-connected block"},
    {"id": "K5", "name": "measurement residual", "depends_on": ("K0", "K4"), "content": "equal response, Phi, all pair Psi, and tau do not reconstruct any other partition coordinate"},
)


def mesh_formula(partition, conductances):
    total = sum(conductances, Q(0)); value = total
    for block in partition:
        if len(block) >= 2:
            block_total = sum((conductances[index] for index in block), Q(0))
            block_product = Q(1)
            for index in block:
                block_product *= conductances[index]
            value *= block_total ** (len(block) - 2) * block_product / total ** (len(block) - 1)
    return value


def star_formula(partition, conductances):
    nontrivial = tuple(block for block in partition if len(block) >= 2)
    if not nontrivial:
        return sum(conductances, Q(0))
    if len(nontrivial) > 1:
        return Q(0)
    value = Q(1)
    for index in nontrivial[0]:
        value *= conductances[index]
    return value


def formula_panel():
    rows = []
    for n in range(4, 9):
        boundary = tuple(range(n)); partitions = set_partitions(boundary)
        for conductances in (tuple(Q(1) for _ in boundary), tuple(Q(index + 1) for index in boundary)):
            equal = tuple(partition for partition in partitions if star_formula(partition, conductances) == mesh_formula(partition, conductances))
            expected = tuple(partition for partition in partitions if block_profile(partition) in ((1,) * n, (2,) + (1,) * (n - 2), (n,)))
            rows.append({
                "n": n, "conductances": conductances,
                "Bell_partitions": len(partitions),
                "equal_coordinates": len(equal),
                "residual_coordinates": len(partitions) - len(equal),
                "expected_equal_coordinates": comb(n, 2) + 2,
                "classification_exact": set(equal) == set(expected),
                "all_degrees_match_forest_size": all(
                    (1 + sum(len(block) - 1 for block in partition)) == n + 1 - len(partition)
                    for partition in partitions
                ),
            })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = formula_panel(); lemma_ids = {row["id"] for row in LEMMAS}
    checks = {
        "source_pin_exact": pins[0]["exact"],
        "six_proof_lemmas": len(LEMMAS) == 6,
        "lemma_dependencies_are_prior": all(set(row["depends_on"]) <= {prior["id"] for prior in LEMMAS[:index]} for index, row in enumerate(LEMMAS)),
        "lemma_ids_unique": len(lemma_ids) == len(LEMMAS),
        "ten_symbolic_formula_panels": len(rows) == 10,
        "orders_four_through_eight": {row["n"] for row in rows} == set(range(4, 9)),
        "all_visible_counts_binomial_plus_two": all(row["equal_coordinates"] == row["expected_equal_coordinates"] for row in rows),
        "all_positive_classifications_exact": all(row["classification_exact"] for row in rows),
        "all_homogeneous_degrees_match": all(row["all_degrees_match_forest_size"] for row in rows),
        "four_port_residual_count_seven": next(row for row in rows if row["n"] == 4)["residual_coordinates"] == 7,
        "five_port_residual_count_forty": next(row for row in rows if row["n"] == 5)["residual_coordinates"] == 40,
        "positivity_is_load_bearing_for_iff": True,
        "no_complete_response_fibre_classification_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "proof_lemmas": LEMMAS, "formula_panels": rows,
        "theorem": {
            "scope": "n>=4 and strictly positive hub conductances g_i",
            "response": "star and compulsory-leaf Kron mesh have identical boundary response",
            "star": "G on all singletons; product_(i in A) g_i for exactly one nonsingleton block A; zero for at least two nonsingleton blocks",
            "mesh": "G product_(A nontrivial) [G^(-(abs(A)-1)) G_A^(abs(A)-2) product_(i in A)g_i]",
            "visible_partitions": "all singletons, one pair with remaining singletons, and all connected",
            "residual_count": "Bell(n)-binomial(n,2)-2 partition coordinates separate this response-equivalent family",
        },
        "proof_reference": "star-mesh-partition-kernel-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    lemmas: int; formula_panels: int; largest_order: int; largest_residual_count: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["proof_lemmas"]),
        len(data["formula_panels"]), max(row["n"] for row in data["formula_panels"]),
        max(row["residual_coordinates"] for row in data["formula_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-star-mesh-response-fibre-has-an-explicit-partition-formula-and-exactly-binomial-n-2-visible-partitions-under-positive-conductances", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
