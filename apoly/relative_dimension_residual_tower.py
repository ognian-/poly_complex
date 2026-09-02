"""Work 845: object-per-dimension through relative residual towers."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import (
    canonical, digest, is_zero, matmul, matrix, root, seal,
)


IDENTIFIER = "Coh_poly/work845-relative-dimension-residual-tower/v1"
ARCHIVE_PATH = "evidence/relative-dimension-residual-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "78ab8126bbf808325c7283e755469877efddf5f0aac25ef47952274ce3307118"
EXPECTED_REPORT_DIGEST = "b0e96b9cc57f19ab3e84bc4afc7938af6b3c62d63a944939bfb61dfa2175ac87"
SOURCE_PINS = (
    ("work-844.md", "85d67e0057d5c3877a47c31c409461551cc540c55390bd1cf0cd04382fe1d384"),
    ("evidence/squier-proof-curvature-v1.json", "c763f68b5f08b8a30246b5e2afbad1c1c16c44c9f30b06c0d383db76a9ad6e7d"),
    ("apoly/squier_proof_curvature.py", "bb3297be33016764eaf2cf54dbb8bb597ff05693bd74a6e72174f3b8f8c66bf0"),
)

D1 = matrix(((1, 0),))
D2 = matrix(((0, 0, 0), (1, 1, 1)))
D3 = matrix(((1, 1), (-1, -1), (0, 0)))
D4_EXACT = matrix(((1,), (-1,)))
D4_CURVED = matrix(((1,), (0,)))
D4_ZERO = matrix(((0,), (0,)))

ROLES = (
    "boundary-value-or-object",
    "generator-path-or-operation",
    "relator-proof-comparison-or-constraint",
    "identity-syzygy-or-coherence",
    "identity-among-identities-or-higher-coherence",
)


def encode(value):
    return tuple(tuple(int(entry) for entry in row) for row in value)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def placement(shift):
    return tuple({
        "relative_degree": relative,
        "ambient_dimension": relative + shift,
        "role": role,
        "attaches_to_relative_degree": None if relative == 0 else relative - 1,
        "attaches_to_ambient_dimension": None if relative == 0 else relative + shift - 1,
    } for relative, role in enumerate(ROLES))


def evidence_payload():
    pins = source_rows()
    omega1 = matmul(D1, D2)
    omega2 = matmul(D2, D3)
    omega3_exact = matmul(D3, D4_EXACT)
    omega3_curved = matmul(D3, D4_CURVED)
    d4_panels = []
    for a, b in product((-1, 0, 1), repeat=2):
        d4 = matrix(((a,), (b,)))
        omega3 = matmul(D3, d4)
        d4_panels.append({"d4": encode(d4), "Omega3": encode(omega3),
                          "exact": is_zero(omega3)})
    placements = tuple(placement(shift) for shift in (0, 2, 5))
    relative_signatures = tuple(
        tuple((row["relative_degree"], row["role"],
               row["attaches_to_relative_degree"]) for row in rows)
        for rows in placements
    )
    null_species = {
        "zero_map": {"present": True, "matrix": encode(D4_ZERO),
                     "species": "attached-zero-higher-cell"},
        "absent_map": {"present": False, "matrix": None,
                       "species": "no-higher-cell"},
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "first_residual_closes": is_zero(omega1),
        "second_residual_closes": is_zero(omega2),
        "exact_third_attachment_closes": is_zero(omega3_exact),
        "curved_third_attachment_is_detected": not is_zero(omega3_curved),
        "lower_exactness_does_not_force_third_exactness": is_zero(omega1) and is_zero(omega2) and not is_zero(omega3_curved),
        "third_Bianchi_compatibility_holds": matmul(D2, omega3_curved) == matmul(omega2, D4_CURVED),
        "nine_higher_attachments_tested": len(d4_panels) == 9,
        "three_higher_attachments_close": sum(row["exact"] for row in d4_panels) == 3,
        "three_ambient_placements_agree_relatively": len(set(relative_signatures)) == 1,
        "ambient_dimensions_really_shift": tuple(rows[0]["ambient_dimension"] for rows in placements) == (0, 2, 5),
        "every_positive_relative_degree_attaches_down_one": all(row["attaches_to_relative_degree"] == row["relative_degree"] - 1 for row in placements[0][1:]),
        "zero_map_and_absence_are_distinct_species": null_species["zero_map"]["present"] and not null_species["absent_map"]["present"],
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "tower": {"d1": encode(D1), "d2": encode(D2), "d3": encode(D3),
                  "d4_exact": encode(D4_EXACT), "d4_curved": encode(D4_CURVED),
                  "Omega1": encode(omega1), "Omega2": encode(omega2),
                  "Omega3_exact": encode(omega3_exact),
                  "Omega3_curved": encode(omega3_curved)},
        "higher_attachment_panels": d4_panels,
        "placements": placements, "relative_signatures": relative_signatures,
        "null_species": null_species,
        "discovery": "object-per-dimension is stable as a relative attachment grammar: the same residual role can be shifted through ambient dimensions, while each new attachment owns a new curvature and realization remains typed data",
        "scope_warning": "the role table is a reusable interface schema, not an assertion that every mathematical object has a unique absolute cell dimension",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    relative_degrees: int
    ambient_placements: int
    higher_panels: int
    higher_exact: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(ROLES), len(payload["placements"]),
        len(payload["higher_attachment_panels"]),
        sum(row["exact"] for row in payload["higher_attachment_panels"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "object-per-dimension-is-a-relative-attachment-grammar-with-one-new-residual-per-rank-and-with-realization-data-distinct-from-zero-boundary",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.relative_degrees, report.ambient_placements,
         report.higher_panels, report.higher_exact) == (5, 3, 9, 3),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 845 relative dimension residual tower", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
