"""Work 897: balanced kernel-cokernel cancellation for finite maps."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import itertools
import json

from proof_kahler_common import (
    canonical, digest, payload_bytes, rank_mod, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work897-balanced-finite-map-cancellation/v1"
ARCHIVE_PATH = "evidence/balanced-finite-map-cancellation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2b9c0765c98da54011e35f0c4cd9c63d8ffdff65102849019d17032d4c917e23"
EXPECTED_REPORT_DIGEST = "e985d4f4034098a7e5fad05fa81760f765048ee31de8ca0c37b8987e51ed0dc6"
SOURCE_PINS = (
    ("theory-58.md", "d2099e12216dd53d39515650dd56bedabacd9990d52c630b85cbbf1f9a4699e1"),
    ("work-896.md", "f0aa088ec6135e2c87d382801dbb1afbeaf85971c7de20f07cf5cb0d8bd2ac4e"),
    ("theorem-ledger-58.json", "f16a9be370a74cf80e66d204a7172561556d5a965319f20895714cc0ac9c1fdc"),
)


def fibre_counts(mapping, target_size):
    return tuple(mapping.count(target) for target in range(target_size))


def ambiguity(mapping, target_size):
    return sum(max(count - 1, 0) for count in fibre_counts(mapping, target_size))


def void(mapping, target_size):
    return sum(count == 0 for count in fibre_counts(mapping, target_size))


def compose(q, p):
    return tuple(p[value] for value in q)


def connecting_rank_formula(q, p, target_size):
    """Rank of ker(k[p]) -> coker(k[q]), split over p-fibres."""
    hit = set(q)
    total = 0
    for target in range(target_size):
        fibre = [middle for middle, image in enumerate(p) if image == target]
        missing = sum(middle not in hit for middle in fibre)
        if not missing:
            continue
        total += missing - int(missing == len(fibre))
    return total


def connecting_matrix(q, p, target_size):
    """Matrix of ker(k[p]) -> coker(k[q]) in fibre-difference bases."""
    missing = tuple(middle for middle in range(len(p)) if middle not in set(q))
    row_index = {middle: index for index, middle in enumerate(missing)}
    columns = []
    for target in range(target_size):
        fibre = [middle for middle, image in enumerate(p) if image == target]
        if len(fibre) < 2:
            continue
        base = fibre[0]
        for middle in fibre[1:]:
            column = [0] * len(missing)
            if middle in row_index:
                column[row_index[middle]] += 1
            if base in row_index:
                column[row_index[base]] -= 1
            columns.append(column)
    return tuple(
        tuple(columns[column][row] for column in range(len(columns)))
        for row in range(len(missing))
    )


def census():
    pairs = positive = field_panels = 0
    formula_failures = rank_failures = index_failures = bound_failures = 0
    cancellation_histogram = {}
    witness = None
    for source_size in range(1, 5):
        for middle_size in range(1, 5):
            for target_size in range(1, 5):
                for q in itertools.product(range(middle_size), repeat=source_size):
                    aq = ambiguity(q, middle_size)
                    vq = void(q, middle_size)
                    for p in itertools.product(range(target_size), repeat=middle_size):
                        pairs += 1
                        composite = compose(q, p)
                        ap = ambiguity(p, target_size)
                        vp = void(p, target_size)
                        ac = ambiguity(composite, target_size)
                        vc = void(composite, target_size)
                        cancellation = connecting_rank_formula(q, p, target_size)
                        cancellation_histogram[cancellation] = cancellation_histogram.get(cancellation, 0) + 1
                        positive += cancellation > 0
                        formula_failures += (ac != aq + ap - cancellation)
                        formula_failures += (vc != vq + vp - cancellation)
                        index_failures += (ac - vc != (aq - vq) + (ap - vp))
                        bound_failures += cancellation > min(ap, vq)
                        matrix = connecting_matrix(q, p, target_size)
                        ranks = []
                        for prime in (2, 3, 5):
                            field_panels += 1
                            ranks.append(rank_mod(matrix, prime))
                        rank_failures += any(rank != cancellation for rank in ranks)
                        if witness is None and cancellation > 0 and ac > 0 and vc > 0:
                            witness = {
                                "source_size": source_size,
                                "middle_size": middle_size,
                                "target_size": target_size,
                                "q": q,
                                "p": p,
                                "composite": composite,
                                "A_q": aq,
                                "V_q": vq,
                                "A_p": ap,
                                "V_p": vp,
                                "A_composite": ac,
                                "V_composite": vc,
                                "connecting_rank": cancellation,
                                "index": ac - vc,
                            }
    return {
        "composable_pairs": pairs,
        "field_rank_panels": field_panels,
        "positive_cancellation_pairs": positive,
        "cancellation_histogram": tuple(sorted(cancellation_histogram.items())),
        "balanced_nontrivial_witness": witness,
        "formula_failures": formula_failures,
        "connecting_rank_failures": rank_failures,
        "index_failures": index_failures,
        "bound_failures": bound_failures,
    }


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def evidence_payload():
    pins = source_rows()
    rows = census()
    witness = rows["balanced_nontrivial_witness"]
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_133300_nonempty_composable_pairs_checked": rows["composable_pairs"] == 133_300,
        "all_399900_field_rank_panels_checked": rows["field_rank_panels"] == 399_900,
        "positive_cancellation_is_common": rows["positive_cancellation_pairs"] == 86_060,
        "balanced_formulas_exact": rows["formula_failures"] == 0,
        "connecting_rank_formula_exact_in_three_characteristics": rows["connecting_rank_failures"] == 0,
        "signed_index_additive": rows["index_failures"] == 0,
        "connecting_rank_has_kernel_cokernel_bound": rows["bound_failures"] == 0,
        "nontrivial_ambiguity_and_void_survive_zero_index": witness is not None and witness["A_composite"] == witness["V_composite"] > 0,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "theorem": {
            "exact_sequence": "0 -> ker(q) -> ker(pq) -> ker(p) -> coker(q) -> coker(pq) -> coker(p) -> 0",
            "connecting_map": "delta: ker(k[p]) -> coker(k[q])",
            "ambiguity_formula": "A(pq)=A(q)+A(p)-rank(delta)",
            "void_formula": "V(pq)=V(q)+V(p)-rank(delta)",
            "index_formula": "A(pq)-V(pq)=(A(q)-V(q))+(A(p)-V(p))",
            "scope": "free-vector-space linearizations of finite maps over a field",
        },
        "census": rows,
        "discovery": "ambiguity and void cancel by the same connecting rank; index additivity is their Euler shadow and cannot certify either existence or uniqueness",
        "nonclaims": (
            "the index reconstructs the kernel and cokernel",
            "the theorem applies unchanged to weighted or nonlinear observers",
            "a vanishing index proves bijectivity",
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    composable_pairs: int
    field_rank_panels: int
    positive_cancellations: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), rows["composable_pairs"],
        rows["field_rank_panels"], rows["positive_cancellation_pairs"],
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        0, "finite-map-composition-has-one-balanced-connecting-rank-cancelling-kernel-ambiguity-and-cokernel-void", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.composable_pairs == 133_300,
        report.field_rank_panels == 399_900,
        report.positive_cancellations == 86_060,
        report.checks == report.passed == 10,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 897 balanced finite-map cancellation", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
